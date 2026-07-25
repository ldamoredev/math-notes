# Mathematics Atlas I — Linear Algebra

> Rebuild from scratch the mathematics your code already runs on.

A bilingual, framework-free technical atlas that reconstructs linear algebra from the axioms: vector spaces, bases and change of basis, linear maps as matrices, elimination, rank and the four subspaces, determinants as volume, orthogonality, projection and least squares, eigenvalues, the spectral theorem, the singular value decomposition, high-dimensional geometry, embeddings, and the numerical reality of floating point.

**Vectors, Spaces, Transformations and Spectra.** Proved · built · stress-tested.

## Who this is for

Someone who is an expert programmer and remembers no mathematics. Both halves matter:

- **Zero mathematics assumed.** Every symbol is declared where it first appears, every definition arrives with the problem that forced it, and every theorem arrives with a proof or an explicit statement that the proof is deferred and to which source.
- **Zero programming explained.** Types, recursion, complexity, immutability, property testing and domain design are assumed completely and never explained.

Honest prerequisites: arithmetic and willingness.

## Scope

This repository is the planning skeleton for the atlas and its spine project, **Spectra**. This pass includes the site architecture, bilingual navigation, the orientation layer, four registries, 18 branch indexes, the v0–v16 Spectra roadmap, the visual identity, the mathematical typesetting pipeline, the source policy and the validation. It does **not** implement Spectra or any atomic notes yet.

English under `content/en/` is canonical. Spanish under `content/es/` is an overlay with English fallback where a translation is missing; at present the overlay is complete. Internal links use local `[[linear-algebra/...]]` wikilinks; other atlases use full external URLs.

## Build

```bash
python3 build.py
```

```bash
python3 scripts/validate_site.py
```

The standard-library fallback renderer keeps the build dependency-light. If Python Markdown is available, the generator uses it. Output is written to `site/`.

To regenerate content or the derived registries after editing branch data:

```bash
python3 scripts/scaffold_content.py --force && python3 scripts/generate_docs.py
```

## Architecture

```text
build.py
content/en/linear-algebra/
content/es/linear-algebra/
static/assets/
static/assets/katex/
scripts/
.github/workflows/deploy.yml
README.md
CONTENT-PLAN.md
SOURCES.md
GLOSSARY.md
NOTATION.md
AGENTS.md
NUMERICAL-POLICY.md
THEOREM-REGISTRY.md
INVARIANT-REGISTRY.md
MISCONCEPTION-REGISTRY.md
```

The generated site includes EN/ES pages, fallback metadata, sidebar and topbar navigation, client-side search, light and dark themes, responsive layouts, `prefers-reduced-motion`, canonical URLs, `hreflang`, JSON-LD, OpenGraph metadata, a sitemap, robots, redirects and a web manifest.

### One architectural divergence: rendered mathematics

No sibling atlas needed typeset mathematics; this one does. LaTeX written between `$...$` and `$$...$$` is lifted out of the Markdown before rendering and re-inserted as an element carrying the source in `data-tex`, a readable text alternative in `aria-label`, and the LaTeX source as visible `<code>`. KaTeX 0.16.11 is **vendored locally** under `static/assets/katex/` and loaded only by pages that contain mathematics. There is no CDN, no Node build step and no JavaScript requirement for the page to make sense. The rationale is recorded in [CONTENT-PLAN.md](CONTENT-PLAN.md).

## Spine project

**Spectra Linear Algebra Engine** — a linear algebra engine built from the axioms to embeddings, where every result is proven, computed and stress-tested numerically. Written from scratch in TypeScript with zero linear-algebra dependencies, across seventeen milestones from the eight vector space axioms to a working semantic retrieval engine.

The method is **prove it, build it, break it**: prove the theorem, implement it from the definitions, then find the input where floating point breaks the identity and explain why.

## Boundaries with the other atlases

- **AI Atlas** owns machine learning. Nothing here trains a model. Embeddings appear as the culminating application of geometry.
- **Low-Level Atlas I** owns IEEE 754 representation. This atlas owns error propagation: conditioning, stability, cancellation, tolerances.
- **Payments Atlas** forbids binary floating point for money because that domain demands decimal exactness. Here floating point is the unavoidable substrate and the work is to measure its error. The contrast is deliberate.

## Series

| Repository | Subject | Status |
|---|---|---|
| `math-notes` | Linear algebra, geometry, spectral theory, numerical linear algebra | this atlas |
| `math-notes-ii` | Analysis, calculus and optimization | planned |
| `math-notes-iii` | Probability, statistics and information | planned |
| `math-notes-iv` | Discrete mathematics, logic and type theory | possible |

Topics belonging to a later atlas are declared out of scope rather than half-covered.

See [AGENTS.md](AGENTS.md), [CONTENT-PLAN.md](CONTENT-PLAN.md) and [NUMERICAL-POLICY.md](NUMERICAL-POLICY.md).
