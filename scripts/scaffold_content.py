#!/usr/bin/env python3
"""Generate the audit-first Mathematics Atlas I content skeleton.

Branch indexes, phase pages and the three derived registries are generated
from `build.py` configuration plus `scripts/branch_data.py`, so the site, the
registries and the roadmap can never drift apart. Hand-written pages
(`start-here`, `must-know`, `notation-registry`) live in this file as literal
text because they are prose, not data.

The command refuses to overwrite an existing file unless --force is given.
Candidate notes stay roadmap entries; they never become empty files.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import build  # noqa: E402
from branch_data import DETAILS  # noqa: E402

UPDATED = "2026-07-24"
CONTENT = ROOT / "content"
SECTION = build.SECTION
ALWAYS_ON = "numerical-linear-algebra-stability-and-verification"

HEADINGS = {
    "en": {
        "introduction": "Introduction", "why": "Why It Matters", "model": "Mental Model",
        "questions": "Questions This Branch Answers", "scope": "Scope", "out": "Out of Scope",
        "dependencies": "Dependencies", "roadmap": "Candidate Note Roadmap",
        "milestone": "Spectra Milestone", "theorems": "Key Theorems",
        "invariants": "Initial Invariants", "failures": "Numerical Failure Modes",
        "misconceptions": "Misconceptions Addressed", "sources": "Primary Sources",
        "connects": "Connects to", "statement": "Statement", "status": "Status", "note": "Note",
        "always_on": "the always-active numerical branch",
        "roadmap_lead": "Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.",
        "theorem_lead": "Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.",
        "invariant_lead": "Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.",
    },
    "es": {
        "introduction": "Introducción", "why": "Por qué importa", "model": "Modelo mental",
        "questions": "Preguntas que responde esta rama", "scope": "Alcance", "out": "Fuera de alcance",
        "dependencies": "Dependencias", "roadmap": "Roadmap de notas candidatas",
        "milestone": "Hito de Spectra", "theorems": "Teoremas clave",
        "invariants": "Invariantes iniciales", "failures": "Modos de fallo numérico",
        "misconceptions": "Misconceptions desarmadas", "sources": "Fuentes primarias",
        "connects": "Conecta con", "statement": "Enunciado", "status": "Estado", "note": "Nota",
        "always_on": "la rama numérica siempre activa",
        "roadmap_lead": "Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.",
        "theorem_lead": "Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.",
        "invariant_lead": "Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.",
    },
}

TAG_GROUP = {
    "Language": "language", "Spaces": "spaces", "Maps": "maps",
    "Structure": "structure", "Spectral": "spectral", "Applied": "applied",
    "Always-on": "always-on", "Orientation": "orientation",
}


def frontmatter(title: str, description: str, tags: list[str], order: int, featured: bool = False) -> str:
    tag_list = ", ".join(tags)
    return (
        "---\n"
        f"title: {title}\n"
        f"description: {description}\n"
        f"tags: [{tag_list}]\n"
        f"order: {order}\n"
        f"updated: {UPDATED}\n"
        f"featured: {'true' if featured else 'false'}\n"
        "draft: false\n"
        "---\n\n"
    )


def write(path: Path, text: str, force: bool) -> bool:
    if path.exists() and not force:
        print(f"[skip] {path.relative_to(ROOT)} already exists")
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return True


def label(slug: str, loc: str) -> str:
    if loc == "es":
        return build.BRANCHES_ES[slug]["label"]
    return build.BRANCHES[slug]["label"]


def summary(slug: str, loc: str) -> str:
    if loc == "es":
        return build.BRANCHES_ES[slug]["summary"]
    return build.BRANCHES[slug]["summary"]


def wikilink(target: str, text: str) -> str:
    return f"[[{SECTION}/{target}|{text}]]"


def branch_index(slug: str, loc: str, order: int) -> str:
    data = DETAILS[slug][loc]
    h = HEADINGS[loc]
    meta = build.BRANCHES[slug]
    group_tag = TAG_GROUP[str(meta["group"])]
    out: list[str] = [
        frontmatter(label(slug, loc), summary(slug, loc), [SECTION, group_tag, "branch-index"], order),
        f"# {label(slug, loc)}\n\n",
        f"## {h['introduction']}\n\n{data['intro']}\n\n",
        f"## {h['why']}\n\n{data['why']}\n\n",
        f"## {h['model']}\n\n{data['model']}\n\n",
        f"## {h['questions']}\n\n",
    ]
    out += [f"- {q}\n" for q in data["questions"]]
    out.append(f"\n## {h['scope']}\n\n{data['scope']}\n\n")
    out.append(f"## {h['out']}\n\n{data['out']}\n\n")
    dependency_tail = "" if slug == ALWAYS_ON else f" Everything here is also read through {wikilink(f'{ALWAYS_ON}/index', h['always_on'])}." if loc == "en" else f" Todo lo de acá se lee además a través de {wikilink(f'{ALWAYS_ON}/index', h['always_on'])}."
    out.append(f"## {h['dependencies']}\n\n{data['dependencies']}{dependency_tail}\n\n")
    out.append(f"## {h['roadmap']}\n\n{h['roadmap_lead']}\n\n")
    out += [f"- `{name}` — {desc}\n" for name, desc in data["candidates"]]
    out.append(f"\n## {h['milestone']}\n\n{data['milestone']}\n\n")
    out.append(f"## {h['theorems']}\n\n{h['theorem_lead']}\n\n")
    out.append(f"| {h['statement']} | {h['status']} | {h['note']} |\n|---|---|---|\n")
    for statement, status, note in data["theorems"]:
        out.append(f"| {statement} | `{status}` | {note} |\n")
    out.append(f"\n## {h['invariants']}\n\n{h['invariant_lead']}\n\n")
    out += [f"- {inv}\n" for inv in data["invariants"]]
    out.append(f"\n## {h['failures']}\n\n{data['failures']}\n\n")
    out.append(f"## {h['misconceptions']}\n\n")
    out += [f"- {m}\n" for m in data["misconceptions"]]
    out.append(f"\n## {h['sources']}\n\n")
    out += [f"- {src} — {annotation}\n" for src, annotation in data["sources"]]
    links = " · ".join(wikilink(f"{target}/index", label(target, loc)) for target in data["connects"])
    roadmap_link = wikilink("spectra-roadmap", "Spectra" if loc == "en" else "Spectra")
    out.append(f"\n**{h['connects']}:** {links} · {roadmap_link}\n")
    return "".join(out)


def phase_page(phase: dict, loc: str, order: int) -> str:
    group = str(phase["key"])
    build.CURRENT_LOCALE = loc
    title = f"{'Phase' if loc == 'en' else 'Fase'} {phase['num']} · {build.GROUP_LABELS[loc][group]}"
    intent = build.UI_STRINGS[loc][f"intent_{group}"]
    tag = build.UI_STRINGS[loc][f"tag_{group}"]
    branches = [s for s in build.BRANCHES if build.BRANCHES[s]["group"] == group]
    out = [
        frontmatter(title, intent, [SECTION, "phase", TAG_GROUP[group]], order),
        f"# {title}\n\n",
        f"**{tag}.** {intent}\n\n",
    ]
    if group == "Orientation":
        entries = [
            ("start-here", "Start Here", "Empezá por acá"),
            ("must-know", "Must Know", "Lo que hay que saber"),
            ("notation-registry", "Notation Registry", "Registro de notación"),
            ("theorem-registry", "Theorem Registry", "Registro de teoremas"),
            ("invariant-registry", "Invariant Registry", "Registro de invariantes"),
            ("misconception-registry", "Misconception Registry", "Registro de misconceptions"),
            ("spectra-roadmap", "Spectra Roadmap", "Roadmap de Spectra"),
        ]
        out.append("## " + ("Orientation pages" if loc == "en" else "Páginas de orientación") + "\n\n")
        out += [f"- {wikilink(slug, en if loc == 'en' else es)}\n" for slug, en, es in entries]
        out.append("\n")
    else:
        out.append("## " + ("Branches in this phase" if loc == "en" else "Ramas de esta fase") + "\n\n")
        for slug in branches:
            out.append(f"- {wikilink(f'{slug}/index', label(slug, loc))} — {summary(slug, loc)}\n")
        out.append("\n## " + ("Spectra milestones reached here" if loc == "en" else "Hitos de Spectra que se alcanzan acá") + "\n\n")
        steps = [s for s in build.SPINE_ROADMAP if any(b in branches for b in s["branches"])]
        for step in steps:
            copy = step[loc]
            out.append(f"- **{step['version']} · {copy['title']}** — {copy['modules']}\n")
        out.append("\n")
    out.append(f"**{HEADINGS[loc]['connects']}:** {wikilink('start-here', 'Start Here' if loc == 'en' else 'Empezá por acá')} · {wikilink('spectra-roadmap', 'Spectra')}\n")
    return "".join(out)


def spectra_roadmap(loc: str, order: int) -> str:
    is_en = loc == "en"
    title = "Spectra Linear Algebra Engine — Roadmap" if is_en else "Spectra Linear Algebra Engine — Roadmap"
    desc = (
        "A linear algebra engine built from the axioms to embeddings, where every result is proven, computed and stress-tested numerically."
        if is_en else
        "Un motor de álgebra lineal construido desde los axiomas hasta los embeddings, donde cada resultado se demuestra, se computa y se somete a estrés numérico."
    )
    out = [
        frontmatter(title, desc, [SECTION, "spectra", "roadmap"], order),
        f"# {title}\n\n",
        (
            "Spectra is the spine project of this atlas: an educational linear algebra engine written from scratch in "
            "TypeScript, with zero linear-algebra dependencies, that grows across seventeen milestones from the vector "
            "space axioms into a working semantic retrieval engine. That arc is deliberate. It closes exactly the "
            "curiosity that started this atlas.\n\n"
            if is_en else
            "Spectra es el proyecto vertebrador de este atlas: un motor de álgebra lineal educativo escrito desde cero en "
            "TypeScript, sin ninguna dependencia de álgebra lineal, que crece a lo largo de diecisiete hitos desde los "
            "axiomas de espacio vectorial hasta un motor de retrieval semántico funcional. Ese arco es deliberado. Cierra "
            "exactamente la curiosidad que originó este atlas.\n\n"
        ),
        ("## The rule every milestone obeys\n\n" if is_en else "## La regla que obedece cada hito\n\n"),
        (
            "A milestone is not finished when the code runs. It is finished when it declares the mathematical objects it "
            "introduces, the formal definitions, the theorems involved, the proofs required, the geometric intuition, the "
            "implementation, the verifiable invariants as property tests, the computational complexity, the expected "
            "numerical behaviour, the numerical failure mode, the verification oracle, and the evidence.\n\n"
            if is_en else
            "Un hito no termina cuando el código corre. Termina cuando declara los objetos matemáticos que introduce, las "
            "definiciones formales, los teoremas involucrados, las demostraciones requeridas, la intuición geométrica, la "
            "implementación, los invariantes verificables como property tests, la complejidad computacional, el "
            "comportamiento numérico esperado, el modo de fallo numérico, el oráculo de verificación y la evidencia.\n\n"
        ),
        ("## Method: prove it, build it, break it\n\n" if is_en else "## Método: demostralo, construilo, rompelo\n\n"),
        (
            "1. **Prove it.** State the theorem, name every hypothesis, and prove it — or declare the proof deferred and say to which source.\n"
            "2. **Build it.** Implement it from the definitions, with no linear-algebra library. The implementation is the evidence that the definition was understood.\n"
            "3. **Break it.** Find the input where the exact identity stops holding in floating point, and explain why it failed there.\n\n"
            "Every theorem milestone must reach step three.\n\n"
            if is_en else
            "1. **Demostralo.** Enunciá el teorema, nombrá cada hipótesis y demostralo, o declará la demostración diferida y decí hacia qué fuente.\n"
            "2. **Construilo.** Implementalo desde las definiciones, sin librería de álgebra lineal. La implementación es la evidencia de que la definición se entendió.\n"
            "3. **Rompelo.** Encontrá la entrada donde la identidad exacta deja de valer en punto flotante, y explicá por qué falló ahí.\n\n"
            "Todo hito de teorema debe llegar al paso tres.\n\n"
        ),
        ("## Conceptual architecture\n\n" if is_en else "## Arquitectura conceptual\n\n"),
        "```text\n"
        "Scalars and Fields\n   ↓\nVectors and Vector Spaces\n   ↓\nBases and Coordinates\n   ↓\nLinear Maps\n   ↓\n"
        "Matrix Representations\n   ├── Elimination and Factorization\n   ├── Subspace Analysis\n"
        "   ├── Inner Product Geometry\n   └── Spectral Decomposition\n   ↓\n"
        "Numerical Kernel\n   ├── Condition Estimation\n   ├── Error Analysis\n   └── Tolerance Policy\n   ↓\n"
        "Applications\n   ├── Least Squares\n   ├── PCA and Low-Rank\n   └── Embedding and Retrieval Engine\n   ↓\n"
        "Verification Harness\n```\n\n",
        (
            "One modular monorepo, not one package per box. Processes are split only for a stated pedagogical reason.\n\n"
            if is_en else
            "Un monorepo modular, no un paquete por caja. Los procesos se separan solo por una razón pedagógica declarada.\n\n"
        ),
        ("## Milestones\n\n" if is_en else "## Hitos\n\n"),
    ]
    for step in build.SPINE_ROADMAP:
        copy = step[loc]
        branches = " · ".join(wikilink(f"{s}/index", label(s, loc)) for s in step["branches"])
        out.append(f"### {step['version']} — {copy['title']}\n\n")
        out.append(f"- **{'Modules' if is_en else 'Módulos'}:** {copy['modules']}\n")
        out.append(f"- **{'Theorems' if is_en else 'Teoremas'}:** {copy['theorems']}\n")
        out.append(f"- **{'Invariant' if is_en else 'Invariante'}:** {copy['invariant']}\n")
        out.append(f"- **{'Numerical failure mode' if is_en else 'Modo de fallo numérico'}:** {copy['failure']}\n")
        out.append(f"- **{'Artifact' if is_en else 'Artefacto'}:** {copy['artifact']}\n")
        out.append(f"- **{'Branches' if is_en else 'Ramas'}:** {branches}\n\n")
    out.append(("## Stack and constraints\n\n" if is_en else "## Stack y restricciones\n\n"))
    out.append(
        "- TypeScript as the canonical implementation language.\n"
        "- Vitest with property-based testing through fast-check.\n"
        "- Python with NumPy and SciPy **only** as a differential-verification oracle and for fixture generation, always declared as such.\n"
        "- Lean 4 for a small, selected set of formalized proofs, in the same role TLA+ plays in the Payments Atlas: a demonstration of rigour, not the primary medium.\n"
        "- React and Vite only for interactive geometric visualizers where they genuinely add something.\n"
        "- Docker Compose only if a lab requires it.\n\n"
        "Zero linear-algebra libraries inside Spectra. Everything runs locally. No paid services. No GPU.\n\n"
        if is_en else
        "- TypeScript como lenguaje canónico de implementación.\n"
        "- Vitest con property-based testing vía fast-check.\n"
        "- Python con NumPy y SciPy **solo** como oráculo de verificación diferencial y para generar fixtures, siempre declarado como tal.\n"
        "- Lean 4 para un conjunto chico y seleccionado de demostraciones formalizadas, en el mismo rol que TLA+ en el Payments Atlas: una demostración de rigor, no el medio principal.\n"
        "- React y Vite solo para visualizadores geométricos interactivos donde aporten realmente.\n"
        "- Docker Compose solo si algún lab lo requiere.\n\n"
        "Cero librerías de álgebra lineal dentro de Spectra. Todo corre localmente. Cero servicios pagos. Cero GPU.\n\n"
    )
    out.append(("## Verification report format\n\n" if is_en else "## Formato del reporte de verificación\n\n"))
    out.append(
        "```text\ntheorem\nstatement\nproof status (proved / cited / deferred)\nimplementation\nproperty tests\n"
        "oracle comparison\ncondition number range tested\nobserved error\ndeclared tolerance\nfailure cases found\n```\n\n"
    )
    out.append(f"**{HEADINGS[loc]['connects']}:** {wikilink('start-here', 'Start Here' if is_en else 'Empezá por acá')} · "
               f"{wikilink('invariant-registry', 'Invariant Registry' if is_en else 'Registro de invariantes')} · "
               f"{wikilink(f'{ALWAYS_ON}/index', label(ALWAYS_ON, loc))}\n")
    return "".join(out)


def theorem_registry(loc: str, order: int) -> str:
    is_en = loc == "en"
    title = "Theorem Registry" if is_en else "Registro de teoremas"
    desc = (
        "Every theorem the atlas states, with an explicit proof status: proved here, cited to a primary source, or deliberately deferred."
        if is_en else
        "Todo teorema que el atlas enuncia, con estado de demostración explícito: demostrado acá, citado a fuente primaria, o deliberadamente diferido."
    )
    out = [
        frontmatter(title, desc, [SECTION, "registry", "theorems"], order),
        f"# {title}\n\n",
        (
            "A theorem without a proof status is not a theorem in this atlas. This registry is generated from the branch "
            "indexes, so it cannot drift away from them. Three statuses exist and no others:\n\n"
            "- `proved` — the proof is written out in the atlas, with every hypothesis named and the strategy explained.\n"
            "- `cited` — the result is used with an exact primary-source reference: author, work, edition, chapter.\n"
            "- `deferred` — the proof is genuinely beyond the level at which the result first appears. The atlas says so, "
            "names the source, and never pretends the result was established here.\n\n"
            if is_en else
            "Un teorema sin estado de demostración no es un teorema en este atlas. Este registro se genera desde los "
            "índices de rama, así que no puede desviarse de ellos. Existen tres estados y ninguno más:\n\n"
            "- `demostrado` — la demostración está escrita en el atlas, con cada hipótesis nombrada y la estrategia explicada.\n"
            "- `citado` — el resultado se usa con referencia exacta a fuente primaria: autor, obra, edición, capítulo.\n"
            "- `diferido` — la demostración excede genuinamente el nivel donde aparece el resultado. El atlas lo dice, "
            "nombra la fuente, y nunca finge que el resultado se estableció acá.\n\n"
        ),
    ]
    total = sum(len(DETAILS[s][loc]["theorems"]) for s in build.BRANCHES)
    counts: dict[str, int] = {}
    for slug in build.BRANCHES:
        for _st, status, _n in DETAILS[slug][loc]["theorems"]:
            counts[status] = counts.get(status, 0) + 1
    summary_line = " · ".join(f"`{k}` {v}" for k, v in sorted(counts.items()))
    out.append(("**Total:** " if is_en else "**Total:** ") + f"{total} — {summary_line}\n\n")
    for slug in build.BRANCHES:
        out.append(f"## {label(slug, loc)}\n\n")
        out.append(f"| {HEADINGS[loc]['statement']} | {HEADINGS[loc]['status']} | {HEADINGS[loc]['note']} |\n|---|---|---|\n")
        for statement, status, note in DETAILS[slug][loc]["theorems"]:
            out.append(f"| {statement} | `{status}` | {note} |\n")
        out.append(f"\n{wikilink(f'{slug}/index', label(slug, loc))}\n\n")
    out.append(f"**{HEADINGS[loc]['connects']}:** {wikilink('invariant-registry', 'Invariant Registry' if is_en else 'Registro de invariantes')} · "
               f"{wikilink('notation-registry', 'Notation Registry' if is_en else 'Registro de notación')} · {wikilink('spectra-roadmap', 'Spectra')}\n")
    return "".join(out)


def invariant_registry(loc: str, order: int) -> str:
    is_en = loc == "en"
    title = "Invariant Registry" if is_en else "Registro de invariantes"
    desc = (
        "Every claim the atlas expects to hold, written so that it can be executed as a property test rather than believed."
        if is_en else
        "Toda afirmación que el atlas espera que valga, escrita para poder ejecutarse como property test en vez de creerse."
    )
    out = [
        frontmatter(title, desc, [SECTION, "registry", "invariants"], order),
        f"# {title}\n\n",
        (
            "An invariant here is a claim that Spectra can check. Exact invariants hold over the rational implementation "
            "with no qualification. Numerical invariants hold within a declared tolerance, and a numerical invariant "
            "without a norm and a tolerance is not an invariant — it is a hope.\n\n"
            "The rule that governs this registry: **a tolerance is never widened to make a failing test pass.** A failing "
            "invariant is investigated. If the tolerance was wrong, the derivation that produced it was wrong, and the "
            "derivation is what gets fixed.\n\n"
            if is_en else
            "Un invariante acá es una afirmación que Spectra puede verificar. Los invariantes exactos valen sobre la "
            "implementación racional sin matices. Los numéricos valen dentro de una tolerancia declarada, y un invariante "
            "numérico sin norma y sin tolerancia no es un invariante: es una esperanza.\n\n"
            "La regla que gobierna este registro: **una tolerancia nunca se ensancha para que pase un test que falla.** Un "
            "invariante que falla se investiga. Si la tolerancia estaba mal, la derivación que la produjo estaba mal, y lo "
            "que se corrige es la derivación.\n\n"
        ),
    ]
    counter = 0
    out.append(f"| ID | {'Invariant' if is_en else 'Invariante'} | {'Branch' if is_en else 'Rama'} | {'Spectra' if is_en else 'Spectra'} |\n|---|---|---|---|\n")
    for slug in build.BRANCHES:
        versions = [s["version"] for s in build.SPINE_ROADMAP if slug in s["branches"]]
        version_cell = ", ".join(versions) if versions else "—"
        for inv in DETAILS[slug][loc]["invariants"]:
            counter += 1
            out.append(f"| LA-{counter:03d} | {inv} | {label(slug, loc)} | {version_cell} |\n")
    out.append("\n")
    out.append(("## Numerical failure modes by branch\n\n" if is_en else "## Modos de fallo numérico por rama\n\n"))
    for slug in build.BRANCHES:
        out.append(f"- **{label(slug, loc)}** — {DETAILS[slug][loc]['failures']}\n")
    out.append("\n")
    out.append(f"**{HEADINGS[loc]['connects']}:** {wikilink('theorem-registry', 'Theorem Registry' if is_en else 'Registro de teoremas')} · "
               f"{wikilink(f'{ALWAYS_ON}/index', label(ALWAYS_ON, loc))} · {wikilink('spectra-roadmap', 'Spectra')}\n")
    return "".join(out)


def misconception_registry(loc: str, order: int) -> str:
    is_en = loc == "en"
    title = "Misconception Registry" if is_en else "Registro de misconceptions"
    desc = (
        "The beliefs this atlas exists to dismantle, gathered in one place with the branch that does the dismantling."
        if is_en else
        "Las creencias que este atlas existe para desarmar, reunidas en un solo lugar con la rama que hace el trabajo."
    )
    out = [
        frontmatter(title, desc, [SECTION, "registry", "misconceptions"], order),
        f"# {title}\n\n",
        (
            "Most of what makes linear algebra feel arbitrary is a small number of load-bearing misconceptions, usually "
            "installed by a course that taught technique without meaning. This registry names them. Three of them carry "
            "the whole atlas:\n\n"
            "1. **A vector is a list of numbers.** It is an element of a space; the list is a representation in a chosen basis.\n"
            "2. **A matrix is a table of numbers.** It is the representation of a linear map in a chosen basis, and without a declared basis it means nothing.\n"
            "3. **Exact identities survive floating point.** They do not. They become measurements with a norm and a tolerance.\n\n"
            if is_en else
            "La mayor parte de lo que hace que el álgebra lineal se sienta arbitraria es un número chico de misconceptions "
            "que sostienen todo lo demás, instaladas en general por un curso que enseñó técnica sin significado. Este "
            "registro las nombra. Tres de ellas cargan el atlas entero:\n\n"
            "1. **Un vector es una lista de números.** Es un elemento de un espacio; la lista es una representación en una base elegida.\n"
            "2. **Una matriz es una tabla de números.** Es la representación de una transformación lineal en una base elegida, y sin base declarada no significa nada.\n"
            "3. **Las identidades exactas sobreviven al punto flotante.** No lo hacen. Se vuelven mediciones con norma y tolerancia.\n\n"
        ),
    ]
    for slug in build.BRANCHES:
        out.append(f"## {label(slug, loc)}\n\n")
        for m in DETAILS[slug][loc]["misconceptions"]:
            out.append(f"- {m}\n")
        out.append(f"\n{wikilink(f'{slug}/index', label(slug, loc))}\n\n")
    out.append(f"**{HEADINGS[loc]['connects']}:** {wikilink('must-know', 'Must Know' if is_en else 'Lo que hay que saber')} · "
               f"{wikilink('theorem-registry', 'Theorem Registry' if is_en else 'Registro de teoremas')}\n")
    return "".join(out)


def section_index(loc: str, order: int) -> str:
    is_en = loc == "en"
    title = "Linear Algebra Index" if is_en else "Índice de Álgebra Lineal"
    desc = (
        "Every page in this atlas: orientation, registries, the Spectra roadmap, eight phases and eighteen branches."
        if is_en else
        "Todas las páginas de este atlas: orientación, registros, roadmap de Spectra, ocho fases y dieciocho ramas."
    )
    out = [
        frontmatter(title, desc, [SECTION, "index"], order),
        f"# {title}\n\n",
        (
            "The full map. Start at Start Here if you are new; use this page when you already know what you are looking for.\n\n"
            if is_en else
            "El mapa completo. Empezá por Empezá por acá si es tu primera vez; usá esta página cuando ya sepas qué estás buscando.\n\n"
        ),
        ("## Orientation\n\n" if is_en else "## Orientación\n\n"),
    ]
    entries = [
        ("start-here", "Start Here", "Empezá por acá"),
        ("must-know", "Must Know", "Lo que hay que saber"),
        ("notation-registry", "Notation Registry", "Registro de notación"),
        ("theorem-registry", "Theorem Registry", "Registro de teoremas"),
        ("invariant-registry", "Invariant Registry", "Registro de invariantes"),
        ("misconception-registry", "Misconception Registry", "Registro de misconceptions"),
        ("spectra-roadmap", "Spectra Roadmap", "Roadmap de Spectra"),
    ]
    out += [f"- {wikilink(slug, en if is_en else es)}\n" for slug, en, es in entries]
    out.append("\n")
    for phase in build.PHASES:
        group = str(phase["key"])
        phase_slug = Path(str(phase["href"])).stem
        heading = f"{'Phase' if is_en else 'Fase'} {phase['num']} · {build.GROUP_LABELS[loc][group]}"
        out.append(f"## {heading}\n\n{wikilink(phase_slug, heading)}\n\n")
        for slug in build.BRANCHES:
            if build.BRANCHES[slug]["group"] != group:
                continue
            meta = build.BRANCHES[slug]
            out.append(f"- {wikilink(f'{slug}/index', label(slug, loc))} — {meta['planned_notes']} "
                       f"{'candidate notes' if is_en else 'notas candidatas'}\n")
        out.append("\n")
    planned = sum(int(m["planned_notes"]) for m in build.BRANCHES.values())
    out.append(
        f"**{'Totals' if is_en else 'Totales'}:** {len(build.BRANCHES)} {'branches' if is_en else 'ramas'} · "
        f"{planned} {'candidate notes' if is_en else 'notas candidatas'} · "
        f"{len(build.SPINE_ROADMAP)} {'Spectra milestones' if is_en else 'hitos de Spectra'}\n"
    )
    return "".join(out)


START_HERE_EN = r"""# Start Here

## What this atlas is

A rebuild of linear algebra from the axioms, written for someone who is an expert programmer and remembers no mathematics. Both halves of that sentence are load-bearing.

**Zero mathematics assumed.** Not "you probably remember derivatives". Not "you have seen matrices before". Every symbol is declared where it first appears, every definition arrives with the problem that forced it, and every theorem arrives with a proof or an explicit statement that the proof is deferred and to which source.

**Zero programming explained.** You will never be told what a type is, what recursion is, what a property test is, or why immutability matters. That knowledge is assumed completely and used constantly.

## Honest prerequisites

Arithmetic and willingness. That is the whole list.

You do not need calculus. You do not need to remember what you did in a university course ten years ago. If you can read `for all x in S, P(x)` after being shown once what it means, you can read this atlas. If you cannot yet, [[linear-algebra/mathematical-language-notation-and-proof/index|the first branch]] teaches exactly that before anything else happens.

## What triggered this

Building a retrieval system and understanding embeddings properly. Watching related concepts land near each other in a vector space, and realizing that the geometry underneath was a black box. An engineer who takes AI systems from demo to production cannot afford a black box there.

This atlas exists to remove it. The end point is [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|a semantic retrieval engine]] rebuilt from the vector space axioms without importing a single library.

## The two corrections that matter most

**A vector is not a list of numbers.** The list is what you get after choosing a basis. Change the basis and the list changes while the vector does not. Polynomials, functions and matrices are vectors too, and every theorem here applies to them.

**A matrix is not a table of numbers.** It is the representation of a linear map in a chosen basis. The columns are the images of the basis vectors. Without a declared basis, $[T]_B$ is meaningless, and Spectra rejects any matrix that arrives without one.

## How the atlas is built

Eight phases, eighteen branches. The order is a dependency order, not a difficulty order:

```text
mathematical language and proof
    ↓
vector spaces and axioms
    ↓
basis, coordinates and change of basis
    ↓
linear maps as matrices
    ↓
elimination and solving
    ↓
rank, subspaces and structure
    ↓
determinant as volume
    ↓
inner products and orthogonality
    ↓
projection and least squares
    ↓
high-dimensional geometry
    ↓
eigenvalues and the spectral theorem
    ↓
singular value decomposition
    ↓
low-rank approximation and embeddings
    ↓
numerical reality and verification
```

One branch, [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|numerical linear algebra, stability and verification]], is always active. It applies to every other branch from the first milestone onward.

## How to read a page

Every branch index declares the same things: what it introduces, why it matters, the mental model, the questions it answers, what is in scope, what is deliberately out of scope, what it depends on, its candidate notes, the Spectra milestone it feeds, its key theorems with proof statuses, its invariants, its numerical failure modes, the misconceptions it dismantles, and its primary sources.

Note types are distinguished, and each has a fixed shape: concept, definition, theorem, proof technique, geometric intuition, computation, numerical lab, misconception, bridge, and application.

## How to read a definition

Slowly, and as a contract. Ask: what is being named? What is quantified, and in which order? What is fixed and what is free? What would break if a condition were removed? The first note of the first branch is exactly this, worked through.

## How to read a proof

A proof is not ceremony. It is the explanation, compressed. Read it once for the shape of the argument, once for the step you did not believe, and once to see which hypothesis each step actually used. If you can say which hypothesis would break the argument if removed, you have read it.

## What Spectra is and how to use it

[[linear-algebra/spectra-roadmap|Spectra]] is a linear algebra engine built from scratch in TypeScript across seventeen milestones, from the eight axioms to a working retrieval engine. It has no linear-algebra dependencies. NumPy and LAPACK appear only as differential-verification oracles, always declared as such.

The method is: **prove it, build it, break it.** Prove the theorem. Implement it from the definitions. Then find the input where floating point breaks the identity, and explain why.

## How to read a tolerance

In exact algebra, $Q^{\top}Q = I$ is an identity. In floating point, $\lVert Q^{\top}Q - I \rVert$ is a small non-zero number whose size depends on the algorithm and on the conditioning of the input.

This atlas never collapses one into the other. Every numerical comparison declares three things: the tolerance, the norm used, and the justification in terms of machine epsilon $\varepsilon$ and the condition number. A comparison without all three is not accepted, and a tolerance is never widened to make a failing test pass.

## What belongs here and what does not

**Here:** linear algebra, geometry, spectral theory, numerical linear algebra, mathematical language and proof.

**Not here:** machine learning of any kind. No training loops, no backpropagation, no model architectures, no transformers. Embeddings appear as the culminating application of geometry, and the model side is linked to the AI Atlas rather than duplicated.

**Deliberately deferred to later atlases in this series:**

- `math-notes-ii` — analysis, calculus and optimization. Limits, the derivative as the best linear approximation, integration, gradients, Jacobians, Hessians, convex optimization.
- `math-notes-iii` — probability, statistics and information. Probability spaces, random variables, concentration, inference, entropy.
- `math-notes-iv` — possibly discrete mathematics, logic and type theory.

Where a topic belongs to one of those, this atlas says so out loud instead of half-covering it.

## Six ways in

- **Absolute Rebuild** — proof → sets → vector spaces → basis → linear maps
- **Geometric Core** — transformations → subspaces → determinant → orthogonality → projection
- **Spectral Path** — eigenvalues → diagonalization → spectral theorem → SVD → low-rank
- **Embeddings and Retrieval** — inner products → cosine similarity → high-dimensional geometry → SVD → semantic search
- **Numerical Engineering** — floating point → conditioning → stability → tolerance → verification
- **Proof Practice** — statements → strategies → writing proofs → property tests → Lean

If you are rebuilding from nothing, take Absolute Rebuild in order and do not skip.

**Connects to:** [[linear-algebra/must-know|Must Know]] · [[linear-algebra/notation-registry|Notation Registry]] · [[linear-algebra/spectra-roadmap|Spectra]]
"""

START_HERE_ES = r"""# Empezá por acá

## Qué es este atlas

Una reconstrucción del álgebra lineal desde los axiomas, escrita para alguien que es programador experto y no recuerda nada de matemática. Las dos mitades de esa frase sostienen todo.

**Cero matemática asumida.** No «seguro te acordás de las derivadas». No «ya viste matrices». Cada símbolo se declara donde aparece por primera vez, cada definición llega con el problema que la forzó, y cada teorema llega con demostración o con la declaración explícita de que se difiere y hacia qué fuente.

**Cero programación explicada.** Nunca se te va a explicar qué es un tipo, qué es la recursión, qué es un property test o por qué importa la inmutabilidad. Ese conocimiento se asume por completo y se usa constantemente.

## Prerrequisitos honestos

Aritmética y disposición. Esa es toda la lista.

No hace falta cálculo. No hace falta acordarse de lo que hiciste en una materia de la facultad hace diez años. Si podés leer `para todo x en S, P(x)` después de que te muestren una vez qué significa, podés leer este atlas. Si todavía no, [[linear-algebra/mathematical-language-notation-and-proof/index|la primera rama]] enseña exactamente eso antes de que pase cualquier otra cosa.

## Qué disparó esto

Construir un sistema de retrieval y entender embeddings a fondo. Ver que los conceptos relacionados caen cerca entre sí en un espacio vectorial, y darme cuenta de que la geometría debajo era una caja negra. Un ingeniero que lleva sistemas de AI de demo a producción no se puede permitir una caja negra ahí.

Este atlas existe para eliminarla. El punto final es [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|un motor de retrieval semántico]] reconstruido desde los axiomas de espacio vectorial sin importar una sola librería.

## Las dos correcciones que más importan

**Un vector no es una lista de números.** La lista es lo que obtenés después de elegir una base. Cambiá la base y la lista cambia mientras el vector no. Los polinomios, las funciones y las matrices también son vectores, y todo teorema de acá les aplica.

**Una matriz no es una tabla de números.** Es la representación de una transformación lineal en una base elegida. Las columnas son las imágenes de los vectores base. Sin base declarada, $[T]_B$ no significa nada, y Spectra rechaza cualquier matriz que llegue sin una.

## Cómo está construido el atlas

Ocho fases, dieciocho ramas. El orden es de dependencias, no de dificultad:

```text
lenguaje matemático y demostración
    ↓
espacios vectoriales y axiomas
    ↓
base, coordenadas y cambio de base
    ↓
transformaciones lineales como matrices
    ↓
eliminación y resolución
    ↓
rango, subespacios y estructura
    ↓
determinante como volumen
    ↓
productos internos y ortogonalidad
    ↓
proyección y mínimos cuadrados
    ↓
geometría en dimensión alta
    ↓
autovalores y teorema espectral
    ↓
descomposición en valores singulares
    ↓
aproximación de rango bajo y embeddings
    ↓
realidad numérica y verificación
```

Una rama, [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|álgebra lineal numérica, estabilidad y verificación]], está siempre activa. Aplica a todas las demás desde el primer hito.

## Cómo leer una página

Todo índice de rama declara lo mismo: qué introduce, por qué importa, el modelo mental, las preguntas que responde, qué está en alcance, qué queda deliberadamente fuera, de qué depende, sus notas candidatas, el hito de Spectra que alimenta, sus teoremas clave con estado de demostración, sus invariantes, sus modos de fallo numérico, las misconceptions que desarma y sus fuentes primarias.

Los tipos de nota están diferenciados y cada uno tiene forma fija: concepto, definición, teorema, técnica de demostración, intuición geométrica, computación, laboratorio numérico, misconception, puente y aplicación.

## Cómo leer una definición

Despacio, y como contrato. Preguntate: ¿qué se está nombrando? ¿Qué se cuantifica, y en qué orden? ¿Qué queda fijo y qué queda libre? ¿Qué se rompería si se quitara una condición? La primera nota de la primera rama es exactamente eso, trabajado.

## Cómo leer una demostración

Una demostración no es ceremonia. Es la explicación, comprimida. Leela una vez por la forma del argumento, una vez por el paso que no creíste, y una vez para ver qué hipótesis usó realmente cada paso. Si podés decir qué hipótesis rompería el argumento al quitarla, la leíste.

## Qué es Spectra y cómo usarlo

[[linear-algebra/spectra-roadmap|Spectra]] es un motor de álgebra lineal construido desde cero en TypeScript a lo largo de diecisiete hitos, desde los ocho axiomas hasta un motor de retrieval funcional. No tiene dependencias de álgebra lineal. NumPy y LAPACK aparecen solo como oráculos de verificación diferencial, siempre declarados como tales.

El método es: **demostralo, construilo, rompelo.** Demostrá el teorema. Implementalo desde las definiciones. Después encontrá la entrada donde el punto flotante rompe la identidad, y explicá por qué.

## Cómo leer una tolerancia

En álgebra exacta, $Q^{\top}Q = I$ es una identidad. En punto flotante, $\lVert Q^{\top}Q - I \rVert$ es un número chico no nulo cuyo tamaño depende del algoritmo y del condicionamiento de la entrada.

Este atlas nunca colapsa uno en el otro. Toda comparación numérica declara tres cosas: la tolerancia, la norma usada, y la justificación en términos del épsilon de máquina $\varepsilon$ y del número de condición. Una comparación sin las tres no se acepta, y una tolerancia nunca se ensancha para que pase un test que falla.

## Qué pertenece acá y qué no

**Acá:** álgebra lineal, geometría, teoría espectral, álgebra lineal numérica, lenguaje matemático y demostración.

**Acá no:** machine learning de ninguna clase. Sin training loops, sin backpropagation, sin arquitecturas de modelos, sin transformers. Los embeddings aparecen como aplicación culminante de la geometría, y el lado de modelos se enlaza al AI Atlas en vez de duplicarse.

**Deliberadamente diferido a atlas posteriores de esta serie:**

- `math-notes-ii` — análisis, cálculo y optimización. Límites, la derivada como mejor aproximación lineal, integración, gradientes, jacobianos, hessianos, optimización convexa.
- `math-notes-iii` — probabilidad, estadística e información. Espacios de probabilidad, variables aleatorias, concentración, inferencia, entropía.
- `math-notes-iv` — posiblemente matemática discreta, lógica y teoría de tipos.

Donde un tema pertenece a alguno de esos, este atlas lo dice en voz alta en vez de cubrirlo a medias.

## Seis maneras de entrar

- **Reconstrucción Absoluta** — demostración → conjuntos → espacios vectoriales → base → transformaciones lineales
- **Núcleo Geométrico** — transformaciones → subespacios → determinante → ortogonalidad → proyección
- **Ruta Espectral** — autovalores → diagonalización → teorema espectral → SVD → rango bajo
- **Embeddings y Retrieval** — productos internos → similaridad coseno → geometría en dimensión alta → SVD → búsqueda semántica
- **Ingeniería Numérica** — punto flotante → condicionamiento → estabilidad → tolerancia → verificación
- **Práctica de Demostración** — enunciados → estrategias → escribir demostraciones → property tests → Lean

Si estás reconstruyendo desde cero, tomá Reconstrucción Absoluta en orden y no saltees.

**Conecta con:** [[linear-algebra/must-know|Lo que hay que saber]] · [[linear-algebra/notation-registry|Registro de notación]] · [[linear-algebra/spectra-roadmap|Spectra]]
"""

MUST_KNOW_EN = r"""# Must Know

Ten ideas. If any one of them is missing, nothing built on top of it will hold. This page is a short, honest map, not a summary of the atlas.

## 1. A vector is an element of a space, not a list of numbers

The eight axioms say what addition and scalar multiplication must satisfy. Anything satisfying them is a vector space, and every theorem in this atlas applies to it: $\mathbb{R}^n$, polynomials, real-valued functions, matrices, infinite sequences. The list of numbers appears only after a basis is chosen, and it changes when the basis changes while the vector does not.

## 2. A basis is a choice, and dimension is a theorem

A basis is a set that spans the space with nothing redundant. That every basis of the same space has the same size is a theorem, not an observation, and it is what makes dimension well defined. The standard basis is convenient, not privileged.

## 3. Coordinates are a description, not the object

Fix a basis $B$ and a vector $v$ acquires a coordinate list $[v]_B$. Fix a different basis and it acquires a different one. Confusing the description with the object is the root of most confusion in the subject, and it is why change of basis is the most underrated idea here.

## 4. A matrix is a linear map written in a chosen basis

Linearity is a severe restriction: it forces the map to be determined entirely by what it does to a basis. Write those images as columns and you have the matrix $[T]_B$. Without a declared basis the grid of numbers means nothing.

## 5. Matrix multiplication is composition

Apply one map, then another. Ask which matrix represents the result. The row-times-column formula falls out of that question, which is also why the product is associative, why it does not commute, and why the association order changes the operation count and not the answer.

## 6. The determinant is oriented volume

Push the unit cube through the map and measure what comes out, sign included. That is the determinant. Multiplicativity becomes obvious, a zero determinant becomes the collapse of a dimension, and cofactor expansion becomes a consequence rather than a definition. It is not a measure of how invertible a matrix is; that is the condition number.

## 7. Rank is how many directions actually survive

A map splits its domain into what survives and what is annihilated, and its codomain into what is reachable and what is not. Rank counts the surviving directions, $\operatorname{rank} + \operatorname{nullity} = n$ always, and the four subspaces are the complete structural description of the map.

## 8. An inner product is what gives you geometry

Length, angle, orthogonality and projection do not exist in a bare vector space. An inner product adds them. Cauchy-Schwarz is what makes the cosine legal, and cosine similarity in a retrieval system is that inner product on normalized vectors and nothing more.

## 9. Eigenvectors are the directions a map leaves alone, and the SVD generalizes that to every matrix

On an eigenvector the map is just multiplication by a number. Symmetric matrices always have an orthonormal eigenbasis — that is the spectral theorem, and covariance, Gram, Hessian and Laplacian matrices are all symmetric. The singular value decomposition extends the idea to every matrix, square or not, invertible or not:

<!-- math-alt: A equals U times Sigma times V transpose, a rotation then an axis-aligned scaling then another rotation -->
$$A = U \Sigma V^{\top}$$

which is a rotation, an axis-aligned scaling, and another rotation. Numerical rank, the pseudoinverse, the condition number, optimal low-rank approximation and PCA all come out of that one factorization.

## 10. Floating point is not the real numbers, and the gap is measurable

Exact identities become approximations. $Q^{\top}Q = I$ becomes $\lVert Q^{\top}Q - I \rVert \le \text{tol}$, and the size of that tolerance depends on the algorithm and on the condition number $\kappa(A) = \sigma_{\max}/\sigma_{\min}$. A small residual proves backward stability, not accuracy. Double precision gives roughly sixteen digits, and a condition number of $10^{12}$ leaves four.

Never compare floats for equality. Every numerical claim declares a norm, a tolerance and a justification.

**Connects to:** [[linear-algebra/start-here|Start Here]] · [[linear-algebra/misconception-registry|Misconception Registry]] · [[linear-algebra/notation-registry|Notation Registry]]
"""

MUST_KNOW_ES = r"""# Lo que hay que saber

Diez ideas. Si falta cualquiera, nada de lo construido encima se sostiene. Esta página es un mapa corto y honesto, no un resumen del atlas.

## 1. Un vector es un elemento de un espacio, no una lista de números

Los ocho axiomas dicen qué deben satisfacer la suma y la multiplicación por escalar. Todo lo que los satisfaga es un espacio vectorial, y todo teorema de este atlas le aplica: $\mathbb{R}^n$, polinomios, funciones reales, matrices, sucesiones infinitas. La lista de números aparece recién después de elegir una base, y cambia cuando cambia la base mientras el vector no.

## 2. Una base es una elección, y la dimensión es un teorema

Una base es un conjunto que genera el espacio sin nada redundante. Que toda base del mismo espacio tenga el mismo tamaño es un teorema, no una observación, y es lo que hace que la dimensión esté bien definida. La base canónica es cómoda, no privilegiada.

## 3. Las coordenadas son una descripción, no el objeto

Fijá una base $B$ y un vector $v$ adquiere una lista de coordenadas $[v]_B$. Fijá otra base y adquiere otra distinta. Confundir la descripción con el objeto es la raíz de casi toda la confusión del área, y es por eso que el cambio de base es la idea más subestimada de acá.

## 4. Una matriz es una transformación lineal escrita en una base elegida

La linealidad es una restricción severa: fuerza a que la transformación quede completamente determinada por lo que le hace a una base. Escribí esas imágenes como columnas y tenés la matriz $[T]_B$. Sin base declarada, la grilla de números no significa nada.

## 5. El producto de matrices es composición

Aplicá una transformación, después otra. Preguntá qué matriz representa el resultado. La fórmula fila por columna cae de esa pregunta, que también es por qué el producto es asociativo, por qué no conmuta, y por qué el orden de asociación cambia la cuenta de operaciones y no la respuesta.

## 6. El determinante es volumen orientado

Pasá el cubo unitario por la transformación y medí lo que sale, signo incluido. Eso es el determinante. La multiplicatividad se vuelve obvia, un determinante nulo se vuelve el colapso de una dimensión, y la expansión de cofactores se vuelve consecuencia y no definición. No es una medida de qué tan invertible es una matriz; eso es el número de condición.

## 7. El rango es cuántas direcciones sobreviven realmente

Una transformación parte su dominio en lo que sobrevive y lo que se aniquila, y su codominio en lo alcanzable y lo no alcanzable. El rango cuenta las direcciones que sobreviven, $\operatorname{rank} + \operatorname{nullity} = n$ siempre, y los cuatro subespacios son la descripción estructural completa de la transformación.

## 8. Un producto interno es lo que te da geometría

Longitud, ángulo, ortogonalidad y proyección no existen en un espacio vectorial pelado. Un producto interno los agrega. Cauchy-Schwarz es lo que hace legal al coseno, y la similaridad coseno en un sistema de retrieval es ese producto interno sobre vectores normalizados y nada más.

## 9. Los autovectores son las direcciones que una transformación deja quietas, y la SVD generaliza eso a toda matriz

Sobre un autovector la transformación es solo multiplicación por un número. Las matrices simétricas siempre tienen una base ortonormal de autovectores —ese es el teorema espectral, y las matrices de covarianza, de Gram, hessianos y laplacianos son todas simétricas. La descomposición en valores singulares extiende la idea a toda matriz, cuadrada o no, invertible o no:

<!-- math-alt: A es igual a U por Sigma por V transpuesta, una rotación, después un escalado alineado con los ejes, después otra rotación -->
$$A = U \Sigma V^{\top}$$

que es una rotación, un escalado alineado con los ejes, y otra rotación. Rango numérico, pseudoinversa, número de condición, aproximación óptima de rango bajo y PCA salen todos de esa única factorización.

## 10. El punto flotante no son los números reales, y la brecha es medible

Las identidades exactas se vuelven aproximaciones. $Q^{\top}Q = I$ se vuelve $\lVert Q^{\top}Q - I \rVert \le \text{tol}$, y el tamaño de esa tolerancia depende del algoritmo y del número de condición $\kappa(A) = \sigma_{\max}/\sigma_{\min}$. Un residuo chico demuestra estabilidad regresiva, no exactitud. La doble precisión da alrededor de dieciséis dígitos, y un número de condición de $10^{12}$ deja cuatro.

Nunca compares floats por igualdad. Toda afirmación numérica declara norma, tolerancia y justificación.

**Conecta con:** [[linear-algebra/start-here|Empezá por acá]] · [[linear-algebra/misconception-registry|Registro de misconceptions]] · [[linear-algebra/notation-registry|Registro de notación]]
"""

NOTATION_EN = r"""# Notation Registry

Every symbol used anywhere in this atlas is declared here and again at its first appearance in a note. Nothing is assumed to have been seen before.

Where this atlas diverges from a primary source, the divergence is recorded at the bottom of this page rather than left for the reader to discover.

## Conventions chosen

- **Vectors are columns.** A vector in $\mathbb{R}^n$ is an $n \times 1$ column. This is a choice, not a fact; Strang and Trefethen use it, and some texts do not.
- **Composition reads right to left.** $(T \circ S)(x) = T(S(x))$, so $[T \circ S] = [T][S]$. This is a convention, and the atlas states it wherever the opposite would also make sense.
- **Indices start at one in mathematical text and at zero in code.** The atlas never silently mixes them.
- **The field is $\mathbb{R}$ unless stated.** Where a result needs $\mathbb{C}$, the requirement is stated explicitly.

## Sets and logic

| Symbol | Reads as | Introduced in |
|---|---|---|
| $x \in S$ | `x` is an element of `S` | Language and proof |
| $S \subseteq T$ | `S` is a subset of `T` | Language and proof |
| $\forall x \in S$ | for every `x` in `S` | Language and proof |
| $\exists x \in S$ | there exists an `x` in `S` | Language and proof |
| $P \implies Q$ | `P` implies `Q` | Language and proof |
| $P \iff Q$ | `P` if and only if `Q` | Language and proof |
| $\emptyset$ | the empty set | Sets and structure |
| $f : V \to W$ | `f` maps from `V` to `W` | Sets and structure |
| $x \mapsto y$ | `x` is sent to `y` | Sets and structure |

## Scalars, fields and spaces

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | naturals, integers, rationals, reals, complexes | Sets and structure |
| $\mathbb{F}$ | an arbitrary field of scalars | Sets and structure |
| $V, W$ | vector spaces | Vector spaces |
| $U \subseteq V$ | `U` is a subspace of `V` | Vector spaces |
| $V \oplus W$ | direct sum | Vector spaces |
| $\mathcal{P}_n$ | polynomials of degree at most `n` | Vector spaces |

## Vectors, bases and coordinates

| Symbol | Reads as | Introduced in |
|---|---|---|
| $v, w, x, b$ | vectors, always columns | Vector spaces |
| $0$ | the zero vector, distinguished from the scalar zero by context and stated when ambiguous | Vector spaces |
| $e_1, \dots, e_n$ | the standard basis, a convention rather than a privileged object | Basis and dimension |
| $B = (b_1, \dots, b_n)$ | an ordered basis | Basis and dimension |
| $\operatorname{span}(S)$ | the span of `S` | Basis and dimension |
| $\dim V$ | the dimension of `V` | Basis and dimension |
| $[v]_B$ | the coordinate vector of `v` relative to `B` | Change of basis |
| $P_{C \leftarrow B}$ | the change-of-basis matrix from `B` to `C` | Change of basis |

## Maps and matrices

| Symbol | Reads as | Introduced in |
|---|---|---|
| $T, S$ | linear maps | Linear maps |
| $[T]_B$ | the matrix of `T` in basis `B`; a matrix without a declared basis is rejected | Linear maps |
| $A, B, Q, R, L, U, P$ | matrices | Linear maps |
| $A^{\top}$ | transpose | Matrix algebra |
| $A^{*}$ | conjugate transpose, used only where $\mathbb{C}$ is in play | Matrix algebra |
| $A^{-1}$ | inverse, when it exists | Matrix algebra |
| $A^{+}$ | Moore-Penrose pseudoinverse | SVD |
| $I$ or $I_n$ | the identity | Matrix algebra |
| $\ker T$ | kernel, the preimage of the zero vector | Linear maps |
| $\operatorname{im} T$ | image | Linear maps |
| $\operatorname{rank} A$ | rank | Rank and subspaces |
| $\operatorname{nullity} A$ | nullity | Rank and subspaces |
| $C(A), R(A), N(A), N(A^{\top})$ | column space, row space, nullspace, left nullspace | Rank and subspaces |
| $\det A$ | determinant | Determinants |
| $\operatorname{tr} A$ | trace | Eigenvalues |
| $A \sim B$ | `A` is similar to `B` | Change of basis |

## Inner products, norms and geometry

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\langle u, v \rangle$ | the inner product of `u` and `v` | Inner products |
| $u \cdot v$ | the dot product, the standard inner product on $\mathbb{R}^n$ | Inner products |
| $\lVert v \rVert$ | the norm of `v`; the 2-norm unless subscripted | Inner products |
| $\lVert v \rVert_1, \lVert v \rVert_2, \lVert v \rVert_\infty$ | the L1, L2 and L-infinity norms | Inner products |
| $\lVert A \rVert_F$ | Frobenius norm | Inner products |
| $\lVert A \rVert_2$ | induced 2-norm, equal to $\sigma_{\max}$ | Numerical |
| $u \perp v$ | `u` is orthogonal to `v` | Inner products |
| $U^{\perp}$ | orthogonal complement of `U` | Inner products |
| $\operatorname{proj}_U v$ | the orthogonal projection of `v` onto `U` | Projections |
| $\cos\theta$ | cosine similarity when applied to normalized vectors | Inner products |

## Spectra and numerics

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\lambda$ | eigenvalue | Eigenvalues |
| $\Lambda$ | diagonal matrix of eigenvalues | Diagonalization |
| $\sigma_1 \ge \dots \ge \sigma_r > 0$ | singular values, ordered | SVD |
| $\Sigma$ | diagonal matrix of singular values | SVD |
| $A = U\Sigma V^{\top}$ | the singular value decomposition | SVD |
| $A_k$ | the best rank-`k` approximation | Low-rank |
| $\kappa(A)$ | condition number; $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$ | Numerical |
| $\varepsilon$ | machine epsilon, $2^{-52} \approx 2.22 \times 10^{-16}$ in binary64 | Numerical |
| $\text{tol}$ | a declared tolerance, always accompanied by a norm and a justification | Numerical |
| $\approx$ | approximately equal, only used where a tolerance has been declared | Numerical |
| $\hat{x}$ | a computed quantity, as opposed to the exact $x$ | Numerical |

## Declared divergences from the primary sources

- **Axler** develops linear algebra without determinants and introduces them late. This atlas keeps that ordering but treats the determinant as oriented volume, which is closer to Strang. Both origins are cited where the two treatments differ.
- **Strang** writes $A = LU$ and emphasizes the column picture; **Trefethen and Bau** write algorithms in a form closer to what a library implements. Where the two notations conflict, this atlas uses Trefethen and Bau for anything numerical and Strang for anything geometric, and says which is in force.
- **Trefethen and Bau** use $m \times n$ with $m \ge n$ throughout for least squares. This atlas follows that convention in the projection and QR material and states it there.
- Some texts define the inner product as linear in the second argument. This atlas is linear in the first, which matters only in the complex case, and the choice is restated wherever $\mathbb{C}$ appears.

**Connects to:** [[linear-algebra/must-know|Must Know]] · [[linear-algebra/theorem-registry|Theorem Registry]] · [[linear-algebra/start-here|Start Here]]
"""

NOTATION_ES = r"""# Registro de notación

Todo símbolo usado en cualquier parte de este atlas se declara acá y otra vez en su primera aparición dentro de una nota. Nada se asume ya visto.

Donde este atlas diverge de una fuente primaria, la divergencia queda registrada al final de esta página en vez de dejarse para que la descubras.

## Convenciones elegidas

- **Los vectores son columnas.** Un vector de $\mathbb{R}^n$ es una columna $n \times 1$. Es una elección, no un hecho; Strang y Trefethen la usan, y algunos textos no.
- **La composición se lee de derecha a izquierda.** $(T \circ S)(x) = T(S(x))$, así que $[T \circ S] = [T][S]$. Es una convención, y el atlas la declara donde lo opuesto también tendría sentido.
- **Los índices empiezan en uno en el texto matemático y en cero en el código.** El atlas nunca los mezcla en silencio.
- **El campo es $\mathbb{R}$ salvo aclaración.** Donde un resultado necesita $\mathbb{C}$, el requisito se declara explícitamente.

## Conjuntos y lógica

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $x \in S$ | `x` pertenece a `S` | Lenguaje y demostración |
| $S \subseteq T$ | `S` es subconjunto de `T` | Lenguaje y demostración |
| $\forall x \in S$ | para todo `x` en `S` | Lenguaje y demostración |
| $\exists x \in S$ | existe un `x` en `S` | Lenguaje y demostración |
| $P \implies Q$ | `P` implica `Q` | Lenguaje y demostración |
| $P \iff Q$ | `P` si y solo si `Q` | Lenguaje y demostración |
| $\emptyset$ | el conjunto vacío | Conjuntos y estructura |
| $f : V \to W$ | `f` va de `V` a `W` | Conjuntos y estructura |
| $x \mapsto y$ | `x` se manda a `y` | Conjuntos y estructura |

## Escalares, campos y espacios

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | naturales, enteros, racionales, reales, complejos | Conjuntos y estructura |
| $\mathbb{F}$ | un campo arbitrario de escalares | Conjuntos y estructura |
| $V, W$ | espacios vectoriales | Espacios vectoriales |
| $U \subseteq V$ | `U` es subespacio de `V` | Espacios vectoriales |
| $V \oplus W$ | suma directa | Espacios vectoriales |
| $\mathcal{P}_n$ | polinomios de grado a lo sumo `n` | Espacios vectoriales |

## Vectores, bases y coordenadas

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $v, w, x, b$ | vectores, siempre columnas | Espacios vectoriales |
| $0$ | el vector cero, distinguido del escalar cero por contexto y aclarado cuando hay ambigüedad | Espacios vectoriales |
| $e_1, \dots, e_n$ | la base canónica, una convención y no un objeto privilegiado | Base y dimensión |
| $B = (b_1, \dots, b_n)$ | una base ordenada | Base y dimensión |
| $\operatorname{span}(S)$ | el span de `S` | Base y dimensión |
| $\dim V$ | la dimensión de `V` | Base y dimensión |
| $[v]_B$ | el vector de coordenadas de `v` respecto de `B` | Cambio de base |
| $P_{C \leftarrow B}$ | la matriz de cambio de base de `B` a `C` | Cambio de base |

## Transformaciones y matrices

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $T, S$ | transformaciones lineales | Transformaciones lineales |
| $[T]_B$ | la matriz de `T` en la base `B`; una matriz sin base declarada se rechaza | Transformaciones lineales |
| $A, B, Q, R, L, U, P$ | matrices | Transformaciones lineales |
| $A^{\top}$ | transpuesta | Álgebra de matrices |
| $A^{*}$ | transpuesta conjugada, usada solo donde interviene $\mathbb{C}$ | Álgebra de matrices |
| $A^{-1}$ | inversa, cuando existe | Álgebra de matrices |
| $A^{+}$ | pseudoinversa de Moore-Penrose | SVD |
| $I$ o $I_n$ | la identidad | Álgebra de matrices |
| $\ker T$ | núcleo, la preimagen del vector cero | Transformaciones lineales |
| $\operatorname{im} T$ | imagen | Transformaciones lineales |
| $\operatorname{rank} A$ | rango | Rango y subespacios |
| $\operatorname{nullity} A$ | nulidad | Rango y subespacios |
| $C(A), R(A), N(A), N(A^{\top})$ | espacio columna, espacio fila, núcleo, núcleo izquierdo | Rango y subespacios |
| $\det A$ | determinante | Determinantes |
| $\operatorname{tr} A$ | traza | Autovalores |
| $A \sim B$ | `A` es similar a `B` | Cambio de base |

## Productos internos, normas y geometría

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\langle u, v \rangle$ | el producto interno de `u` y `v` | Productos internos |
| $u \cdot v$ | el producto punto, el producto interno estándar en $\mathbb{R}^n$ | Productos internos |
| $\lVert v \rVert$ | la norma de `v`; la norma 2 salvo subíndice | Productos internos |
| $\lVert v \rVert_1, \lVert v \rVert_2, \lVert v \rVert_\infty$ | las normas L1, L2 y L-infinito | Productos internos |
| $\lVert A \rVert_F$ | norma de Frobenius | Productos internos |
| $\lVert A \rVert_2$ | norma 2 inducida, igual a $\sigma_{\max}$ | Numérica |
| $u \perp v$ | `u` es ortogonal a `v` | Productos internos |
| $U^{\perp}$ | complemento ortogonal de `U` | Productos internos |
| $\operatorname{proj}_U v$ | la proyección ortogonal de `v` sobre `U` | Proyecciones |
| $\cos\theta$ | similaridad coseno cuando se aplica a vectores normalizados | Productos internos |

## Espectros y numérica

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\lambda$ | autovalor | Autovalores |
| $\Lambda$ | matriz diagonal de autovalores | Diagonalización |
| $\sigma_1 \ge \dots \ge \sigma_r > 0$ | valores singulares, ordenados | SVD |
| $\Sigma$ | matriz diagonal de valores singulares | SVD |
| $A = U\Sigma V^{\top}$ | la descomposición en valores singulares | SVD |
| $A_k$ | la mejor aproximación de rango `k` | Rango bajo |
| $\kappa(A)$ | número de condición; $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$ | Numérica |
| $\varepsilon$ | épsilon de máquina, $2^{-52} \approx 2.22 \times 10^{-16}$ en binary64 | Numérica |
| $\text{tol}$ | una tolerancia declarada, siempre acompañada de una norma y una justificación | Numérica |
| $\approx$ | aproximadamente igual, usado solo donde se declaró una tolerancia | Numérica |
| $\hat{x}$ | una cantidad calculada, por oposición al `x` exacto | Numérica |

## Divergencias declaradas respecto de las fuentes primarias

- **Axler** desarrolla el álgebra lineal sin determinantes y los introduce tarde. Este atlas conserva ese orden pero trata al determinante como volumen orientado, que está más cerca de Strang. Ambos orígenes se citan donde los dos tratamientos difieren.
- **Strang** escribe $A = LU$ y enfatiza la column picture; **Trefethen y Bau** escriben algoritmos en una forma más cercana a lo que implementa una librería. Donde las dos notaciones chocan, este atlas usa Trefethen y Bau para todo lo numérico y Strang para todo lo geométrico, y aclara cuál rige.
- **Trefethen y Bau** usan $m \times n$ con $m \ge n$ en todo el tratamiento de mínimos cuadrados. Este atlas sigue esa convención en el material de proyección y QR y lo declara ahí.
- Algunos textos definen el producto interno como lineal en el segundo argumento. Este atlas es lineal en el primero, lo que solo importa en el caso complejo, y la elección se repite donde aparece $\mathbb{C}$.

**Conecta con:** [[linear-algebra/must-know|Lo que hay que saber]] · [[linear-algebra/theorem-registry|Registro de teoremas]] · [[linear-algebra/start-here|Empezá por acá]]
"""


ROOT_ORDER = {
    "index": 0, "start-here": 1, "must-know": 2,
    "notation-registry": 3, "theorem-registry": 4,
    "invariant-registry": 5, "misconception-registry": 6,
    "spectra-roadmap": 7,
}

HAND_WRITTEN = {
    "start-here": {
        "en": ("Start Here", "How to read this atlas with no remembered mathematics and full programming expertise.", START_HERE_EN),
        "es": ("Empezá por acá", "Cómo leer este atlas sin recordar nada de matemática y con expertise total en programación.", START_HERE_ES),
    },
    "must-know": {
        "en": ("Must Know", "The ten ideas without which nothing else in this atlas holds together.", MUST_KNOW_EN),
        "es": ("Lo que hay que saber", "Las diez ideas sin las cuales nada del resto de este atlas se sostiene.", MUST_KNOW_ES),
    },
    "notation-registry": {
        "en": ("Notation Registry", "Every symbol used in this atlas, declared once, with the divergences from Axler, Strang and Trefethen recorded.", NOTATION_EN),
        "es": ("Registro de notación", "Todo símbolo usado en este atlas, declarado una vez, con las divergencias respecto de Axler, Strang y Trefethen registradas.", NOTATION_ES),
    },
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    args = parser.parse_args()
    written = 0

    for loc in build.LOCALES:
        build.CURRENT_LOCALE = loc
        base = CONTENT / loc / SECTION

        written += write(base / "index.md", section_index(loc, ROOT_ORDER["index"]), args.force)
        for slug, per_locale in HAND_WRITTEN.items():
            title, desc, body = per_locale[loc]
            tags = [SECTION, "orientation"] + (["registry"] if slug.endswith("-registry") else [])
            text = frontmatter(title, desc, tags, ROOT_ORDER[slug], featured=(slug == "start-here" and loc == "en"))
            written += write(base / f"{slug}.md", text + body, args.force)

        written += write(base / "theorem-registry.md", theorem_registry(loc, ROOT_ORDER["theorem-registry"]), args.force)
        written += write(base / "invariant-registry.md", invariant_registry(loc, ROOT_ORDER["invariant-registry"]), args.force)
        written += write(base / "misconception-registry.md", misconception_registry(loc, ROOT_ORDER["misconception-registry"]), args.force)
        written += write(base / "spectra-roadmap.md", spectra_roadmap(loc, ROOT_ORDER["spectra-roadmap"]), args.force)

        for index, phase in enumerate(build.PHASES):
            slug = Path(str(phase["href"])).stem
            written += write(base / f"{slug}.md", phase_page(phase, loc, 8 + index), args.force)

        for index, slug in enumerate(build.BRANCHES):
            written += write(base / slug / "index.md", branch_index(slug, loc, 20 + index), args.force)

    build.CURRENT_LOCALE = build.DEFAULT_LOCALE
    print(f"Wrote {written} files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
