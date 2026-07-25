#!/usr/bin/env python3
"""Validate the generated Mathematics Atlas I without third-party dependencies."""
from __future__ import annotations

import json
import re
import struct
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
CONTENT = ROOT / "content"
LOCALES = ("en", "es")

# Mirrors build.BRANCHES planned_notes without importing the generator.
PLANNED_NOTES = {
    "mathematical-language-notation-and-proof": 9,
    "sets-functions-relations-and-structure": 8,
    "vectors-vector-spaces-and-axioms": 9,
    "span-independence-basis-and-dimension": 9,
    "coordinates-change-of-basis-and-similarity": 8,
    "linear-maps-and-their-matrices": 9,
    "matrix-algebra-composition-and-inverses": 8,
    "linear-systems-elimination-and-factorization": 9,
    "rank-nullspace-and-the-four-subspaces": 8,
    "determinants-volume-and-orientation": 8,
    "inner-products-norms-and-orthogonality": 10,
    "projections-least-squares-and-qr": 9,
    "eigenvalues-eigenvectors-and-diagonalization": 10,
    "symmetric-matrices-spectral-theorem-and-quadratic-forms": 9,
    "singular-value-decomposition-and-low-rank-structure": 10,
    "high-dimensional-geometry-and-the-failure-of-intuition": 9,
    "embeddings-similarity-and-semantic-geometry": 9,
    "numerical-linear-algebra-stability-and-verification": 10,
}
SECTION = "linear-algebra"


class DocumentParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.body: dict[str, str] = {}
        self.ids: set[str] = set()
        self.classes: set[str] = set()
        self.refs: list[str] = []
        self.canonicals: list[str] = []
        self.alternates: dict[str, str] = {}
        self.meta: dict[str, list[str]] = {}
        self.title_parts: list[str] = []
        self.json_ld = 0
        self._title = False

    def handle_starttag(self, tag: str, attrs_raw: list[tuple[str, str | None]]) -> None:
        attrs = {k: v or "" for k, v in attrs_raw}
        if tag == "html":
            self.lang = attrs.get("lang", "")
        if tag == "body":
            self.body = attrs
        if attrs.get("id"):
            self.ids.add(attrs["id"])
        self.classes.update(attrs.get("class", "").split())
        for key in ("href", "src"):
            if attrs.get(key):
                self.refs.append(attrs[key])
        rel = attrs.get("rel", "")
        if tag == "link" and rel == "canonical":
            self.canonicals.append(attrs.get("href", ""))
        if tag == "link" and rel == "alternate" and attrs.get("hreflang"):
            self.alternates[attrs["hreflang"]] = attrs.get("href", "")
        if tag == "meta":
            key = attrs.get("name") or attrs.get("property")
            if key:
                self.meta.setdefault(key, []).append(attrs.get("content", ""))
        if tag == "script" and attrs.get("type") == "application/ld+json":
            self.json_ld += 1
        if tag == "title":
            self._title = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "title":
            self._title = False

    def handle_data(self, data: str) -> None:
        if self._title:
            self.title_parts.append(data)

    @property
    def title(self) -> str:
        return "".join(self.title_parts).strip()


def parse_html(path: Path) -> DocumentParser:
    parser = DocumentParser()
    parser.feed(path.read_text(encoding="utf-8"))
    return parser


def local_target(source: Path, value: str) -> tuple[Path | None, str]:
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or value.startswith(("mailto:", "data:", "javascript:")):
        return None, ""
    raw = unquote(parsed.path)
    target = source if not raw else ((SITE / raw.lstrip("/")) if raw.startswith("/") else source.parent / raw)
    target = target.resolve()
    try:
        target.relative_to(SITE.resolve())
    except ValueError:
        return Path("/__outside_site__"), ""
    if raw.endswith("/") or target.is_dir():
        target = target / "index.html"
    return target, unquote(parsed.fragment)


def png_dimensions(path: Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    if len(data) != 24 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return 0, 0
    return struct.unpack(">II", data[16:24])


def main() -> int:
    errors: list[str] = []
    required = (
        "index.html", "robots.txt", "sitemap.xml", "site.webmanifest", ".nojekyll",
        "favicon.svg", "apple-touch-icon.png", "assets/atlas.css", "assets/search.js",
        "assets/icon-192.png", "assets/icon-512.png", "assets/og-image.svg", "assets/og-image.png",
        "assets/math.js", "assets/katex/katex.min.js", "assets/katex/katex.min.css",
        "en/index.html", "es/index.html", "en/search.json", "es/search.json",
    )
    for rel in required:
        if not (SITE / rel).exists():
            errors.append(f"missing generated artifact: site/{rel}")
    if errors:
        return finish(errors)

    canonical = sorted((CONTENT / "en" / SECTION).rglob("*.md"))
    overlays = sorted((CONTENT / "es" / SECTION).rglob("*.md"))
    branches = [p for p in canonical if p.name == "index.md" and len(p.relative_to(CONTENT / "en" / SECTION).parts) == 2]
    atomic = [p for p in canonical if p.name != "index.md" and len(p.relative_to(CONTENT / "en" / SECTION).parts) == 2]
    if len(canonical) != 34:
        errors.append(f"expected 34 canonical skeleton pages, found {len(canonical)}")
    if len(overlays) != 34:
        errors.append(f"expected 34 Spanish overlays, found {len(overlays)}")
    if {p.relative_to(CONTENT / "es") for p in overlays} != {p.relative_to(CONTENT / "en") for p in canonical}:
        errors.append("EN/ES path parity failure")
    if len(branches) != 18:
        errors.append(f"expected 18 branch indexes, found {len(branches)}")
    if atomic:
        errors.append(f"expected no atomic notes in skeleton, found {len(atomic)}")
    candidate_total = 0
    for path in branches:
        raw = path.read_text(encoding="utf-8")
        block = re.search(r"(?ims)^##\s+Candidate Note Roadmap\s*$\n(.*?)(?=^##\s+|\Z)", raw)
        candidates = re.findall(r"(?m)^-\s+`([^`]+)`\s+—\s+", block.group(1) if block else "")
        candidate_total += len(candidates)
        expected = PLANNED_NOTES[path.parent.name]
        if len(candidates) != expected:
            errors.append(f"{path.relative_to(ROOT)}: expected {expected} candidates, found {len(candidates)}")
    if candidate_total != sum(PLANNED_NOTES.values()):
        errors.append(f"expected {sum(PLANNED_NOTES.values())} candidate notes, found {candidate_total}")

    html_paths = sorted(SITE.rglob("*.html"))
    expected_html = 1 + 2 * (len(canonical) + 1) + len(canonical)
    if len(html_paths) != expected_html:
        errors.append(f"expected {expected_html} HTML files, found {len(html_paths)}")
    docs = {p.resolve(): parse_html(p) for p in html_paths}
    for path, doc in docs.items():
        rel = path.relative_to(SITE.resolve()).as_posix()
        if not doc.lang:
            errors.append(f"{rel}: missing html lang")
        if not doc.title:
            errors.append(f"{rel}: missing title")
        if len(doc.canonicals) != 1:
            errors.append(f"{rel}: expected one canonical")
        if "unresolved-link" in doc.classes:
            errors.append(f"{rel}: unresolved wikilink")
        if rel in {"en/index.html", "es/index.html"}:
            raw = path.read_text(encoding="utf-8")
            if "hero-drawing" not in doc.classes:
                errors.append(f"{rel}: missing basis-transformation-spectrum-map hero drawing")
            if "basis-transformation-spectrum-map" not in doc.ids:
                errors.append(f"{rel}: hero drawing is missing its stable id")
            if "PROVED · BUILT · STRESS-TESTED" not in raw and "DEMOSTRADO · CONSTRUIDO · PUESTO A PRUEBA" not in raw:
                errors.append(f"{rel}: missing method badge")
            for figure in ("det", "3.00", "3.65", "0.82", "4.44"):
                if figure not in raw:
                    errors.append(f"{rel}: hero readout is missing the computed figure {figure}")
        parts = Path(rel).parts
        localized_page = parts and parts[0] in LOCALES and rel != f"{parts[0]}/index.html"
        if localized_page:
            for hreflang in ("en", "es", "x-default"):
                if hreflang not in doc.alternates:
                    errors.append(f"{rel}: missing hreflang {hreflang}")
            if doc.json_ld != 1:
                errors.append(f"{rel}: expected one JSON-LD block")
        for value in doc.refs:
            parsed = urlsplit(value)
            if not parsed.scheme and not parsed.netloc and ".md" in parsed.path:
                errors.append(f"{rel}: Markdown target leaked into HTML: {value}")
            target, fragment = local_target(path, value)
            if target is None:
                continue
            if not target.exists():
                errors.append(f"{rel}: missing local target {value}")
            elif fragment and target.suffix == ".html":
                target_doc = docs.get(target.resolve())
                if target_doc and fragment not in target_doc.ids:
                    errors.append(f"{rel}: missing fragment #{fragment} in {target.relative_to(SITE)}")

    for locale in LOCALES:
        search = json.loads((SITE / locale / "search.json").read_text(encoding="utf-8"))
        if len(search) != len(canonical):
            errors.append(f"{locale}/search.json: expected {len(canonical)} entries, found {len(search)}")
        if any(item.get("translation_status") != "native" for item in search):
            errors.append(f"{locale}/search.json: unexpected fallback with complete overlay set")

    manifest = json.loads((SITE / "site.webmanifest").read_text(encoding="utf-8"))
    if manifest.get("name") != "Mathematics Atlas I — Linear Algebra":
        errors.append("manifest name mismatch")
    if manifest.get("theme_color") != "#7A6FE0":
        errors.append("manifest theme color mismatch")
    if png_dimensions(SITE / "assets/icon-192.png") != (192, 192):
        errors.append("icon-192.png dimensions mismatch")
    if png_dimensions(SITE / "assets/icon-512.png") != (512, 512):
        errors.append("icon-512.png dimensions mismatch")
    if png_dimensions(SITE / "assets/og-image.png") != (1200, 630):
        errors.append("og-image.png dimensions mismatch")

    try:
        root = ET.parse(SITE / "sitemap.xml").getroot()
        urls = root.findall("{http://www.sitemaps.org/schemas/sitemap/0.9}url")
        if len(urls) != 1 + 2 * (len(canonical) + 1):
            errors.append(f"sitemap URL count mismatch: {len(urls)}")
    except ET.ParseError as exc:
        errors.append(f"invalid sitemap XML: {exc}")

    generated = "\n".join(p.read_text(encoding="utf-8") for p in (SITE / "en").rglob("*.html"))
    for residual in ("Aureus", "ledger-flow-map", "double-entry", "Statecraft", "Faultline", "payment intent"):
        if residual in generated:
            errors.append(f"residual source-Atlas term: {residual}")

    # Mathematics is typeset locally. No page may reach for a CDN, and no math
    # block may ship without a readable text alternative.
    math_pages = 0
    for path in html_paths:
        raw = path.read_text(encoding="utf-8")
        for host in ("cdn.jsdelivr.net", "cdnjs.cloudflare.com", "unpkg.com", "//katex.org"):
            if host in raw:
                errors.append(f"{path.relative_to(SITE)}: KaTeX must be served locally, found {host}")
        blocks = re.findall(r'<(?:span|div) class="math[^"]*"[^>]*>', raw)
        if blocks:
            math_pages += 1
        for block in blocks:
            if 'role="math"' not in block:
                errors.append(f"{path.relative_to(SITE)}: math block without role=math")
            alt = re.search(r'aria-label="([^"]*)"', block)
            if not alt or not alt.group(1).strip():
                errors.append(f"{path.relative_to(SITE)}: math block without a readable text alternative")
            if "assets/katex/katex.min.js" not in raw:
                errors.append(f"{path.relative_to(SITE)}: page has math but does not load local KaTeX")
                break
    if math_pages == 0:
        errors.append("no page contains typeset mathematics; the KaTeX pipeline is not exercised")

    # An exact-equality float comparison anywhere in the content would
    # contradict the atlas's own numerical policy.
    for path in sorted((CONTENT).rglob("*.md")):
        text = path.read_text(encoding="utf-8")
        for pattern in (r"===\s*0\.0", r"==\s*0\.0", r"toBe\(0\.", r"assertEqual\([^)]*0\.\d"):
            if re.search(pattern, text):
                errors.append(f"{path.relative_to(ROOT)}: exact float equality in example code")
    return finish(errors, len(html_paths), len(branches), candidate_total)


def finish(errors: list[str], pages: int = 0, branches: int = 0, candidates: int = 0) -> int:
    for error in errors:
        print(f"[error] {error}", file=sys.stderr)
    if errors:
        print(f"Validation failed with {len(errors)} error(s).", file=sys.stderr)
        return 1
    print(f"Validated {pages} HTML files, {branches} branches, {candidates} candidate notes, EN/ES parity, local links, SEO, PWA, and brand assets.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
