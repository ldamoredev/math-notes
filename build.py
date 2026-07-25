#!/usr/bin/env python3
"""Build Mathematics Atlas I as a static bilingual knowledge site.

The canonical notes live in content/en/. Translated overlays live in
content/<locale>/ with the same relative paths. The generated site is written
to site/<locale>/ plus a small language landing page at site/index.html.

This atlas diverges from its siblings in exactly one way: it renders
mathematics. LaTeX written between $...$ and $$...$$ is lifted out of the
Markdown before rendering, stored as data attributes, and typeset client-side
by a locally vendored KaTeX. Without JavaScript the LaTeX source stays visible
and every block carries a readable text alternative. See CONTENT-PLAN.md.
"""
from __future__ import annotations

import hashlib
import html
import json
import math
import os
import re
import shutil
import sys
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONTENT_ROOT = ROOT / "content"
CANONICAL_CONTENT = CONTENT_ROOT / "en"
STATIC = ROOT / "static"
OUT = ROOT / "site"

SECTION = "linear-algebra"
LOCALES = ("en", "es")
DEFAULT_LOCALE = "en"
CURRENT_LOCALE = DEFAULT_LOCALE

SITE_NAME = "Mathematics Atlas I — Linear Algebra"
SITE_SHORT_NAME = "Mathematics Atlas I"
SITE_AUTHOR = "Lautaro Damore"
SITE_URL = os.environ.get("SITE_URL", "https://ldamoredev.github.io/math-notes").rstrip("/")
GITHUB_URL = os.environ.get("GITHUB_URL", "https://github.com/ldamoredev/math-notes")
THEME_COLOR = "#7A6FE0"

# Cross-repository references always use full external URLs. Wikilinks stay
# inside this atlas. Only atlases with a real, non-forced boundary are listed.
RELATED_ATLASES = (
    {
        "key": "ai",
        "site": "https://ldamoredev.github.io/ai-notes",
        "github": "https://github.com/ldamoredev/ai-notes",
        "accent": "basis",
        "en": {"title": "AI Atlas", "summary": "Models, prompting, retrieval, agents, evaluation, and production AI. It owns how embeddings are trained and used. This atlas owns the geometry they live in and stops before any machine learning."},
        "es": {"title": "AI Atlas", "summary": "Modelos, prompting, retrieval, agentes, evaluación y AI en producción. Es dueño de cómo se entrenan y se usan los embeddings. Este atlas es dueño de la geometría donde viven y se detiene antes de cualquier machine learning."},
    },
    {
        "key": "lowlevel-i",
        "site": "https://ldamoredev.github.io/lowlevel-notes",
        "github": "https://github.com/ldamoredev/lowlevel-notes",
        "accent": "transform",
        "en": {"title": "Low-Level Atlas I", "summary": "Bits, memory, and IEEE 754 representation. It owns how a float is stored. This atlas owns how the error it carries propagates through an algorithm."},
        "es": {"title": "Low-Level Atlas I", "summary": "Bits, memoria y representación IEEE 754. Es dueño de cómo se almacena un float. Este atlas es dueño de cómo se propaga el error que ese float arrastra a través de un algoritmo."},
    },
    {
        "key": "payments",
        "site": "https://ldamoredev.github.io/payments-financial-systems-notes",
        "github": "https://github.com/ldamoredev/payments-financial-systems-notes",
        "accent": "invariant",
        "en": {"title": "Payments & Financial Systems Atlas", "summary": "Exact money forbids binary floating point because the domain demands decimal exactness. Here floating point is the unavoidable substrate and the work is to measure its error, not to escape it. The contrast is deliberate."},
        "es": {"title": "Payments & Financial Systems Atlas", "summary": "El dinero exacto prohíbe el punto flotante binario porque el dominio exige exactitud decimal. Acá el punto flotante es el sustrato inevitable y el trabajo es medir su error, no evitarlo. El contraste es deliberado."},
    },
    {
        "key": "wasm-ai",
        "site": "https://ldamoredev.github.io/wasm-ai-notes",
        "github": "https://github.com/ldamoredev/wasm-ai-notes",
        "accent": "approx",
        "en": {"title": "WebAssembly AI Atlas", "summary": "Numeric kernels, quantization, and inference at the edge. It owns how a matrix product is compiled and scheduled. This atlas owns what that product means and when it stops being accurate."},
        "es": {"title": "WebAssembly AI Atlas", "summary": "Kernels numéricos, cuantización e inferencia en el borde. Es dueño de cómo se compila y agenda un producto de matrices. Este atlas es dueño de qué significa ese producto y cuándo deja de ser exacto."},
    },
)

SITE_DESCRIPTION = (
    "A proof-first technical atlas that rebuilds linear algebra from the axioms: vector "
    "spaces, bases and change of basis, linear maps as matrices, elimination, rank, "
    "determinants as volume, orthogonality, projection and least squares, eigenvalues, "
    "the spectral theorem, the SVD, high-dimensional geometry, embeddings, and the "
    "numerical reality of floating point."
)
SITE_DESCRIPTION_ES = (
    "Un atlas técnico proof-first que reconstruye el álgebra lineal desde los axiomas: "
    "espacios vectoriales, bases y cambio de base, transformaciones lineales como "
    "matrices, eliminación, rango, determinantes como volumen, ortogonalidad, proyección "
    "y mínimos cuadrados, autovalores, teorema espectral, SVD, geometría en dimensión "
    "alta, embeddings y la realidad numérica del punto flotante."
)
SITE_KEYWORDS = [
    "linear algebra", "vector space", "change of basis", "linear transformation",
    "matrix representation", "gaussian elimination", "LU factorization", "rank",
    "four fundamental subspaces", "determinant", "inner product", "orthogonality",
    "Gram-Schmidt", "QR factorization", "least squares", "eigenvalues", "eigenvectors",
    "spectral theorem", "singular value decomposition", "SVD", "low-rank approximation",
    "PCA", "high-dimensional geometry", "Johnson-Lindenstrauss", "embeddings",
    "cosine similarity", "condition number", "numerical stability", "floating point",
    "mathematical proof", "property-based testing", "TypeScript", "Lean 4",
]

OG_LOCALE = {"en": "en_US", "es": "es_ES"}
LOCALE_LABEL = {"en": "EN", "es": "ES"}
LOCALE_NAME = {"en": "English", "es": "Español"}

PHASES = [
    {"key": "Orientation", "num": "00", "href": "linear-algebra/phase-00-orientation.html", "icon": "compass"},
    {"key": "Language", "num": "01", "href": "linear-algebra/phase-01-language-proof-and-structure.html", "icon": "proof"},
    {"key": "Spaces", "num": "02", "href": "linear-algebra/phase-02-vector-spaces.html", "icon": "vector"},
    {"key": "Maps", "num": "03", "href": "linear-algebra/phase-03-linear-maps-and-matrices.html", "icon": "transform"},
    {"key": "Structure", "num": "04", "href": "linear-algebra/phase-04-structure-and-geometry.html", "icon": "subspace"},
    {"key": "Spectral", "num": "05", "href": "linear-algebra/phase-05-spectral-theory.html", "icon": "spectrum"},
    {"key": "Applied", "num": "06", "href": "linear-algebra/phase-06-applied-geometry-and-computation.html", "icon": "hyperspace"},
    {"key": "Always-on", "num": "★", "href": "linear-algebra/phase-always-on.html", "icon": "tolerance"},
]
PHASE_KEYS = tuple(p["key"] for p in PHASES)
ORIENTATION_ENTRY_CARDS = (("start-here", "compass", "indigo"), ("must-know", "spark", "invariant"), ("index", "grid", "chalk"))

BRANCHES = {
    "mathematical-language-notation-and-proof": {
        "label": "Mathematical Language, Notation & Proof",
        "group": "Language",
        "summary": "Sets, quantifiers, implication, negation, and the proof techniques — direct, contrapositive, contradiction, induction, construction, uniqueness, counterexample — that make every later theorem readable.",
        "accent": "proof", "icon": "proof", "planned_notes": 9,
    },
    "sets-functions-relations-and-structure": {
        "label": "Sets, Functions, Relations & Structure",
        "group": "Language",
        "summary": "Functions with explicit domain and codomain, injectivity and surjectivity, composition and inverses, equivalence relations, and the minimum group and field theory that makes scalars behave.",
        "accent": "chalk", "icon": "sets", "planned_notes": 8,
    },
    "vectors-vector-spaces-and-axioms": {
        "label": "Vectors, Vector Spaces & Axioms",
        "group": "Spaces",
        "summary": "The eight axioms, what breaks when each is removed, subspaces, and the non-obvious spaces — polynomials, functions, matrices, sequences — that prove a vector is not a list of numbers.",
        "accent": "indigo", "icon": "vector", "planned_notes": 9,
    },
    "span-independence-basis-and-dimension": {
        "label": "Span, Independence, Basis & Dimension",
        "group": "Spaces",
        "summary": "Linear combination, span, dependence, the basis and dimension theorems, coordinate vectors, extension and reduction to a basis, and why the standard basis is a convention rather than a privilege.",
        "accent": "basis", "icon": "basis", "planned_notes": 9,
    },
    "coordinates-change-of-basis-and-similarity": {
        "label": "Coordinates, Change of Basis & Similarity",
        "group": "Spaces",
        "summary": "The most underrated idea in the subject: one object, many representations. Change-of-basis matrices, their invertibility, similarity, and the invariants that survive a change of coordinates.",
        "accent": "basis", "icon": "grid", "planned_notes": 8,
    },
    "linear-maps-and-their-matrices": {
        "label": "Linear Maps & Their Matrices",
        "group": "Maps",
        "summary": "Linearity as a severe and useful restriction, determination by the action on a basis, kernel and image, isomorphisms, and the geometric catalogue: rotation, reflection, scaling, shear, projection.",
        "accent": "transform", "icon": "transform", "planned_notes": 9,
    },
    "matrix-algebra-composition-and-inverses": {
        "label": "Matrix Algebra, Composition & Inverses",
        "group": "Maps",
        "summary": "Matrix multiplication derived from function composition rather than asserted as a rule, non-commutativity read geometrically, transpose, block structure, invertibility, and the real cost of a product.",
        "accent": "transform", "icon": "matrix", "planned_notes": 8,
    },
    "linear-systems-elimination-and-factorization": {
        "label": "Linear Systems, Elimination & Factorization",
        "group": "Maps",
        "summary": "Row and column readings of a system, Gaussian elimination, echelon forms, pivots, partial pivoting and why it is not optional, LU and PLU, and why nobody inverts a matrix to solve a system.",
        "accent": "indigo", "icon": "elimination", "planned_notes": 9,
    },
    "rank-nullspace-and-the-four-subspaces": {
        "label": "Rank, Nullspace & the Four Subspaces",
        "group": "Structure",
        "summary": "Rank and nullity, column space, row space, nullspace, left nullspace, their orthogonality relations, the fundamental theorem of linear algebra, and why numerical rank is a function of a declared tolerance.",
        "accent": "indigo", "icon": "subspace", "planned_notes": 8,
    },
    "determinants-volume-and-orientation": {
        "label": "Determinants, Volume & Orientation",
        "group": "Structure",
        "summary": "The determinant as the signed volume scale factor of a linear map, characterized axiomatically, computed through LU, with cofactor expansion arriving as a consequence and never as a definition.",
        "accent": "transform", "icon": "volume", "planned_notes": 8,
    },
    "inner-products-norms-and-orthogonality": {
        "label": "Inner Products, Norms & Orthogonality",
        "group": "Structure",
        "summary": "Inner products axiomatically, norms and metrics, Cauchy-Schwarz, angle and cosine similarity, orthogonal complements, orthonormal bases, orthogonal matrices as isometries, and Gram-Schmidt in both forms.",
        "accent": "basis", "icon": "angle", "planned_notes": 10,
    },
    "projections-least-squares-and-qr": {
        "label": "Projections, Least Squares & QR",
        "group": "Structure",
        "summary": "Orthogonal projection and its idempotent symmetric matrix, the normal equations, QR by Gram-Schmidt and by Householder, least squares as geometry, and why QR beats the normal equations.",
        "accent": "invariant", "icon": "projection", "planned_notes": 9,
    },
    "eigenvalues-eigenvectors-and-diagonalization": {
        "label": "Eigenvalues, Eigenvectors & Diagonalization",
        "group": "Spectral",
        "summary": "Invariant directions, the characteristic polynomial and why it is never the numerical method, algebraic versus geometric multiplicity, defective matrices, power iteration, and the QR algorithm.",
        "accent": "invariant", "icon": "eigen", "planned_notes": 10,
    },
    "symmetric-matrices-spectral-theorem-and-quadratic-forms": {
        "label": "Symmetric Matrices, Spectral Theorem & Quadratic Forms",
        "group": "Spectral",
        "summary": "Why symmetry forces real eigenvalues and an orthogonal eigenbasis, quadratic forms as ellipsoids, definiteness and its criteria, Cholesky, the Rayleigh quotient, and covariance as a geometric object.",
        "accent": "proof", "icon": "spectrum", "planned_notes": 9,
    },
    "singular-value-decomposition-and-low-rank-structure": {
        "label": "Singular Value Decomposition & Low-Rank Structure",
        "group": "Spectral",
        "summary": "Every linear map is a rotation, a scaling and a rotation. Singular values, numerical rank, the pseudoinverse, Eckart-Young, truncated SVD, PCA, compression, and the link to the four subspaces.",
        "accent": "approx", "icon": "svd", "planned_notes": 10,
    },
    "high-dimensional-geometry-and-the-failure-of-intuition": {
        "label": "High-Dimensional Geometry & the Failure of Intuition",
        "group": "Applied",
        "summary": "Measured, not asserted: near-orthogonality of random vectors, volume and distance concentration, the curse of dimensionality, Johnson-Lindenstrauss, and when high dimension helps instead of hurting.",
        "accent": "approx", "icon": "hyperspace", "planned_notes": 9,
    },
    "embeddings-similarity-and-semantic-geometry": {
        "label": "Embeddings, Similarity & Semantic Geometry",
        "group": "Applied",
        "summary": "An embedding as a purely geometric object: cosine versus inner product versus Euclidean distance, normalization, anisotropy, dimensionality reduction, exact versus approximate search, and recall.",
        "accent": "basis", "icon": "embedding", "planned_notes": 9,
    },
    "numerical-linear-algebra-stability-and-verification": {
        "label": "Numerical Linear Algebra, Stability & Verification",
        "group": "Always-on",
        "summary": "Machine epsilon, forward and backward error, catastrophic cancellation, matrix norms, condition number, algorithm stability, pathological matrices, declared tolerances, and executable verification.",
        "accent": "error", "icon": "tolerance", "planned_notes": 10,
    },
}

BRANCHES_ES = {
    "mathematical-language-notation-and-proof": {
        "label": "Lenguaje Matemático, Notación y Demostración",
        "summary": "Conjuntos, cuantificadores, implicación, negación y las técnicas de demostración —directa, contrapositiva, contradicción, inducción, construcción, unicidad, contraejemplo— que hacen legible cada teorema posterior.",
    },
    "sets-functions-relations-and-structure": {
        "label": "Conjuntos, Funciones, Relaciones y Estructura",
        "summary": "Funciones con dominio y codominio explícitos, inyectividad y sobreyectividad, composición e inversas, relaciones de equivalencia, y la teoría mínima de grupos y campos que hace que los escalares se comporten.",
    },
    "vectors-vector-spaces-and-axioms": {
        "label": "Vectores, Espacios Vectoriales y Axiomas",
        "summary": "Los ocho axiomas, qué se rompe al quitar cada uno, subespacios, y los espacios no obvios —polinomios, funciones, matrices, sucesiones— que demuestran que un vector no es una lista de números.",
    },
    "span-independence-basis-and-dimension": {
        "label": "Span, Independencia, Base y Dimensión",
        "summary": "Combinación lineal, span, dependencia, los teoremas de base y dimensión, vectores de coordenadas, extensión y reducción a base, y por qué la base canónica es una convención y no un privilegio.",
    },
    "coordinates-change-of-basis-and-similarity": {
        "label": "Coordenadas, Cambio de Base y Similaridad",
        "summary": "La idea más subestimada del área: un objeto, muchas representaciones. Matrices de cambio de base, su invertibilidad, similaridad, y los invariantes que sobreviven a un cambio de coordenadas.",
    },
    "linear-maps-and-their-matrices": {
        "label": "Transformaciones Lineales y sus Matrices",
        "summary": "La linealidad como restricción severa y útil, determinación por la acción sobre una base, núcleo e imagen, isomorfismos, y el catálogo geométrico: rotación, reflexión, escalado, shear, proyección.",
    },
    "matrix-algebra-composition-and-inverses": {
        "label": "Álgebra de Matrices, Composición e Inversas",
        "summary": "El producto de matrices derivado de la composición de funciones en vez de afirmado como regla, la no conmutatividad leída geométricamente, transpuesta, bloques, invertibilidad y el costo real de un producto.",
    },
    "linear-systems-elimination-and-factorization": {
        "label": "Sistemas Lineales, Eliminación y Factorización",
        "summary": "Lecturas por filas y por columnas de un sistema, eliminación gaussiana, formas escalonadas, pivotes, pivoteo parcial y por qué no es opcional, LU y PLU, y por qué nadie invierte una matriz para resolver un sistema.",
    },
    "rank-nullspace-and-the-four-subspaces": {
        "label": "Rango, Núcleo y los Cuatro Subespacios",
        "summary": "Rango y nulidad, espacio columna, espacio fila, núcleo, núcleo izquierdo, sus relaciones de ortogonalidad, el teorema fundamental del álgebra lineal, y por qué el rango numérico depende de una tolerancia declarada.",
    },
    "determinants-volume-and-orientation": {
        "label": "Determinantes, Volumen y Orientación",
        "summary": "El determinante como factor de escala de volumen orientado de una transformación lineal, caracterizado axiomáticamente, calculado vía LU, con la expansión de cofactores como consecuencia y nunca como definición.",
    },
    "inner-products-norms-and-orthogonality": {
        "label": "Productos Internos, Normas y Ortogonalidad",
        "summary": "Productos internos axiomáticos, normas y métricas, Cauchy-Schwarz, ángulo y similaridad coseno, complementos ortogonales, bases ortonormales, matrices ortogonales como isometrías, y Gram-Schmidt en sus dos formas.",
    },
    "projections-least-squares-and-qr": {
        "label": "Proyecciones, Mínimos Cuadrados y QR",
        "summary": "La proyección ortogonal y su matriz idempotente y simétrica, las ecuaciones normales, QR por Gram-Schmidt y por Householder, mínimos cuadrados como geometría, y por qué QR le gana a las ecuaciones normales.",
    },
    "eigenvalues-eigenvectors-and-diagonalization": {
        "label": "Autovalores, Autovectores y Diagonalización",
        "summary": "Direcciones invariantes, el polinomio característico y por qué nunca es el método numérico, multiplicidad algebraica versus geométrica, matrices defectivas, power iteration y el algoritmo QR.",
    },
    "symmetric-matrices-spectral-theorem-and-quadratic-forms": {
        "label": "Matrices Simétricas, Teorema Espectral y Formas Cuadráticas",
        "summary": "Por qué la simetría fuerza autovalores reales y una base ortonormal de autovectores, formas cuadráticas como elipsoides, definitud y sus criterios, Cholesky, cociente de Rayleigh, y la covarianza como objeto geométrico.",
    },
    "singular-value-decomposition-and-low-rank-structure": {
        "label": "Descomposición en Valores Singulares y Estructura de Rango Bajo",
        "summary": "Toda transformación lineal es una rotación, un escalado y una rotación. Valores singulares, rango numérico, pseudoinversa, Eckart-Young, SVD truncada, PCA, compresión y el vínculo con los cuatro subespacios.",
    },
    "high-dimensional-geometry-and-the-failure-of-intuition": {
        "label": "Geometría en Dimensión Alta y el Fracaso de la Intuición",
        "summary": "Medido, no afirmado: casi-ortogonalidad de vectores aleatorios, concentración de volumen y de distancias, la maldición de la dimensionalidad, Johnson-Lindenstrauss, y cuándo la dimensión alta ayuda en vez de estorbar.",
    },
    "embeddings-similarity-and-semantic-geometry": {
        "label": "Embeddings, Similaridad y Geometría Semántica",
        "summary": "Un embedding como objeto puramente geométrico: coseno versus producto interno versus distancia euclídea, normalización, anisotropía, reducción de dimensionalidad, búsqueda exacta versus aproximada, y recall.",
    },
    "numerical-linear-algebra-stability-and-verification": {
        "label": "Álgebra Lineal Numérica, Estabilidad y Verificación",
        "summary": "Épsilon de máquina, error hacia adelante y hacia atrás, cancelación catastrófica, normas matriciales, número de condición, estabilidad de algoritmos, matrices patológicas, tolerancias declaradas y verificación ejecutable.",
    },
}

GROUP_LABELS = {
    "en": {
        "Orientation": "Orientation",
        "Language": "Language, Proof and Structure",
        "Spaces": "Vector Spaces",
        "Maps": "Linear Maps and Matrices",
        "Structure": "Structure and Geometry",
        "Spectral": "Spectral Theory",
        "Applied": "Applied Geometry and Computation",
        "Always-on": "Always Active",
    },
    "es": {
        "Orientation": "Orientación",
        "Language": "Lenguaje, Demostración y Estructura",
        "Spaces": "Espacios Vectoriales",
        "Maps": "Transformaciones Lineales y Matrices",
        "Structure": "Estructura y Geometría",
        "Spectral": "Teoría Espectral",
        "Applied": "Geometría Aplicada y Computación",
        "Always-on": "Siempre Activo",
    },
}

SPINE_BRANCHES = tuple(BRANCHES)

SPINE_ROADMAP = [
    {
        "version": "v0", "icon": "vector",
        "branches": ["vectors-vector-spaces-and-axioms", "sets-functions-relations-and-structure"],
        "en": {"title": "Scalars, vectors and the axioms", "modules": "Field abstraction over exact rationals and floats, generic vector type, the eight axioms as property tests, non-obvious spaces.",
               "invariant": "The eight axioms hold exactly over ℚ; float addition already violates associativity.",
               "failure": "Dimension mismatch, silent coercion between fields, and float non-associativity mistaken for a bug.",
               "theorems": "Uniqueness of the zero vector; uniqueness of additive inverses; 0·v = 0.",
               "artifact": "Spectra v0 kernel with an executable axiom suite over two fields."},
        "es": {"title": "Escalares, vectores y los axiomas", "modules": "Abstracción de campo sobre racionales exactos y floats, tipo vector genérico, los ocho axiomas como property tests, espacios no obvios.",
               "invariant": "Los ocho axiomas valen exactamente sobre ℚ; la suma en float ya viola la asociatividad.",
               "failure": "Dimensiones incompatibles, coerción silenciosa entre campos y no-asociatividad del float confundida con un bug.",
               "theorems": "Unicidad del vector cero; unicidad del inverso aditivo; 0·v = 0.",
               "artifact": "Kernel Spectra v0 con una suite ejecutable de axiomas sobre dos campos."},
    },
    {
        "version": "v1", "icon": "basis",
        "branches": ["span-independence-basis-and-dimension", "coordinates-change-of-basis-and-similarity"],
        "en": {"title": "Span, independence, basis and coordinates", "modules": "Span, independence test, basis extraction, dimension, coordinate vectors, change-of-basis matrices, round-trips.",
               "invariant": "Coordinates round-trip exactly over ℚ; a basis of an n-dimensional space has exactly n elements; change of basis is invertible.",
               "failure": "Near-dependent vectors declared independent because the pivot tolerance was never stated.",
               "theorems": "Steinitz exchange lemma; every basis of a finite-dimensional space has the same cardinality.",
               "artifact": "Spectra v1 basis engine with exact and floating-point backends."},
        "es": {"title": "Span, independencia, base y coordenadas", "modules": "Span, test de independencia, extracción de base, dimensión, vectores de coordenadas, matrices de cambio de base, round-trips.",
               "invariant": "Las coordenadas hacen round-trip exacto sobre ℚ; una base de un espacio de dimensión n tiene exactamente n elementos; el cambio de base es invertible.",
               "failure": "Vectores casi dependientes declarados independientes porque nunca se declaró la tolerancia de pivote.",
               "theorems": "Lema de intercambio de Steinitz; toda base de un espacio de dimensión finita tiene el mismo cardinal.",
               "artifact": "Motor de bases Spectra v1 con backends exacto y de punto flotante."},
    },
    {
        "version": "v2", "icon": "transform",
        "branches": ["linear-maps-and-their-matrices", "matrix-algebra-composition-and-inverses"],
        "en": {"title": "Linear maps and matrix representation", "modules": "Linear maps as first-class functions, linearity checked by property testing, matrix derived from the action on a basis, composition, similarity.",
               "invariant": "T(ax + by) = aT(x) + bT(y); matrix(T ∘ S) = matrix(T) · matrix(S); a representation without a declared basis is rejected.",
               "failure": "A matrix passed between two modules that assumed different bases.",
               "theorems": "A linear map is determined by its values on a basis; matrix multiplication is the composition of maps.",
               "artifact": "Spectra v2 representation layer where every matrix carries its basis."},
        "es": {"title": "Transformaciones lineales y representación matricial", "modules": "Transformaciones como funciones de primera clase, linealidad verificada por property testing, matriz derivada de la acción sobre una base, composición, similaridad.",
               "invariant": "T(ax + by) = aT(x) + bT(y); matrix(T ∘ S) = matrix(T) · matrix(S); una representación sin base declarada se rechaza.",
               "failure": "Una matriz pasada entre dos módulos que asumían bases distintas.",
               "theorems": "Una transformación lineal queda determinada por sus valores sobre una base; el producto de matrices es la composición.",
               "artifact": "Capa de representación Spectra v2 donde cada matriz carga su base."},
    },
    {
        "version": "v3", "icon": "elimination",
        "branches": ["linear-systems-elimination-and-factorization"],
        "en": {"title": "Elimination, LU and solving", "modules": "Gaussian elimination, partial pivoting, LU and PLU, forward and backward substitution, singularity detection, measured cost.",
               "invariant": "PA = LU within a declared tolerance; the residual ‖Ax − b‖ is reported, never assumed to be zero.",
               "failure": "An ill-conditioned system whose numerical solution is garbage while the residual still looks small.",
               "theorems": "Existence of an LU factorization with partial pivoting; growth factor bounds.",
               "artifact": "Spectra v3 solver with a pivoting comparison harness."},
        "es": {"title": "Eliminación, LU y resolución", "modules": "Eliminación gaussiana, pivoteo parcial, LU y PLU, sustitución hacia adelante y hacia atrás, detección de singularidad, costo medido.",
               "invariant": "PA = LU dentro de una tolerancia declarada; el residuo ‖Ax − b‖ se reporta, nunca se asume cero.",
               "failure": "Un sistema mal condicionado cuya solución numérica es basura mientras el residuo sigue pareciendo chico.",
               "theorems": "Existencia de factorización LU con pivoteo parcial; cotas del factor de crecimiento.",
               "artifact": "Solver Spectra v3 con un harness de comparación de pivoteo."},
    },
    {
        "version": "v4", "icon": "subspace",
        "branches": ["rank-nullspace-and-the-four-subspaces"],
        "en": {"title": "Rank, nullspace and the four subspaces", "modules": "Reduced row echelon form, rank, a basis for the nullspace, column space, row space, left nullspace, orthogonality relations.",
               "invariant": "rank + nullity = number of columns; row space ⟂ nullspace; column space ⟂ left nullspace; numerical rank declares its tolerance.",
               "failure": "Rank computed from exact zero tests on floating-point pivots.",
               "theorems": "Rank-nullity theorem; the fundamental theorem of linear algebra.",
               "artifact": "Spectra v4 subspace analyzer with a tolerance-parameterized rank."},
        "es": {"title": "Rango, núcleo y los cuatro subespacios", "modules": "Forma escalonada reducida, rango, base del núcleo, espacio columna, espacio fila, núcleo izquierdo, relaciones de ortogonalidad.",
               "invariant": "rango + nulidad = número de columnas; espacio fila ⟂ núcleo; espacio columna ⟂ núcleo izquierdo; el rango numérico declara su tolerancia.",
               "failure": "Rango calculado con tests de cero exacto sobre pivotes en punto flotante.",
               "theorems": "Teorema rango-nulidad; teorema fundamental del álgebra lineal.",
               "artifact": "Analizador de subespacios Spectra v4 con rango parametrizado por tolerancia."},
    },
    {
        "version": "v5", "icon": "volume",
        "branches": ["determinants-volume-and-orientation"],
        "en": {"title": "Determinant as volume", "modules": "Determinant through LU, oriented volume interpretation, multiplicativity, elementary-operation effects, cofactor expansion as a corollary.",
               "invariant": "det(AB) = det(A)det(B); det(Aᵀ) = det(A); a row swap flips the sign; det(A) = 0 exactly when A is singular.",
               "failure": "Scaling a matrix by 0.1 to drive its determinant near zero while its condition number never changes.",
               "theorems": "Uniqueness of the alternating multilinear normalized form; multiplicativity of the determinant.",
               "artifact": "Spectra v5 determinant module with an explicit anti-cofactor benchmark."},
        "es": {"title": "El determinante como volumen", "modules": "Determinante vía LU, interpretación de volumen orientado, multiplicatividad, efecto de operaciones elementales, cofactores como corolario.",
               "invariant": "det(AB) = det(A)det(B); det(Aᵀ) = det(A); intercambiar filas cambia el signo; det(A) = 0 exactamente cuando A es singular.",
               "failure": "Escalar una matriz por 0.1 para llevar su determinante cerca de cero mientras su número de condición no cambia.",
               "theorems": "Unicidad de la forma multilineal alternada normalizada; multiplicatividad del determinante.",
               "artifact": "Módulo de determinante Spectra v5 con un benchmark explícito anti-cofactores."},
    },
    {
        "version": "v6", "icon": "angle",
        "branches": ["inner-products-norms-and-orthogonality"],
        "en": {"title": "Inner products, norms and orthogonality", "modules": "Abstract inner product, L1/L2/L∞/Frobenius norms, angle and cosine similarity, classical and modified Gram-Schmidt, orthogonal matrices.",
               "invariant": "Cauchy-Schwarz and the triangle inequality hold; orthogonal matrices preserve the 2-norm; ‖QᵀQ − I‖ stays below an algorithm-dependent declared tolerance.",
               "failure": "Classical Gram-Schmidt losing orthogonality on nearly dependent columns while modified Gram-Schmidt survives.",
               "theorems": "Cauchy-Schwarz inequality; Pythagoras for orthogonal vectors; orthogonal matrices are isometries.",
               "artifact": "Spectra v6 orthogonality kit that measures loss of orthogonality instead of assuming it away."},
        "es": {"title": "Productos internos, normas y ortogonalidad", "modules": "Producto interno abstracto, normas L1/L2/L∞/Frobenius, ángulo y similaridad coseno, Gram-Schmidt clásico y modificado, matrices ortogonales.",
               "invariant": "Valen Cauchy-Schwarz y la desigualdad triangular; las matrices ortogonales preservan la norma 2; ‖QᵀQ − I‖ se mantiene bajo una tolerancia declarada dependiente del algoritmo.",
               "failure": "Gram-Schmidt clásico perdiendo ortogonalidad sobre columnas casi dependientes mientras el modificado sobrevive.",
               "theorems": "Desigualdad de Cauchy-Schwarz; Pitágoras para vectores ortogonales; las matrices ortogonales son isometrías.",
               "artifact": "Kit de ortogonalidad Spectra v6 que mide la pérdida de ortogonalidad en vez de asumirla nula."},
    },
    {
        "version": "v7", "icon": "projection",
        "branches": ["projections-least-squares-and-qr"],
        "en": {"title": "Projection, least squares and QR", "modules": "Orthogonal projection onto a subspace, projection matrices, normal equations, QR by Gram-Schmidt and Householder, least squares through QR.",
               "invariant": "P² = P; P = Pᵀ; the residual is orthogonal to the column space; QR beats the normal equations on ill-conditioned input.",
               "failure": "Normal equations squaring the condition number and destroying half the available digits.",
               "theorems": "Existence and uniqueness of the orthogonal projection; the least-squares normal equations; Householder QR backward stability.",
               "artifact": "Spectra v7 least-squares engine with a side-by-side conditioning study."},
        "es": {"title": "Proyección, mínimos cuadrados y QR", "modules": "Proyección ortogonal sobre un subespacio, matrices de proyección, ecuaciones normales, QR por Gram-Schmidt y Householder, mínimos cuadrados vía QR.",
               "invariant": "P² = P; P = Pᵀ; el residuo es ortogonal al espacio columna; QR le gana a las ecuaciones normales con entradas mal condicionadas.",
               "failure": "Las ecuaciones normales elevando al cuadrado el número de condición y destruyendo la mitad de los dígitos disponibles.",
               "theorems": "Existencia y unicidad de la proyección ortogonal; ecuaciones normales de mínimos cuadrados; estabilidad regresiva de Householder QR.",
               "artifact": "Motor de mínimos cuadrados Spectra v7 con un estudio de condicionamiento lado a lado."},
    },
    {
        "version": "v8", "icon": "tolerance",
        "branches": ["numerical-linear-algebra-stability-and-verification"],
        "en": {"title": "Numerical reality", "modules": "Machine epsilon, induced matrix norms, condition number and its estimation, forward and backward error, catastrophic cancellation, the project tolerance policy.",
               "invariant": "Every numerical comparison declares a tolerance, a norm, and a justification in terms of ε and the condition number.",
               "failure": "The Hilbert matrix: a computed solution that is entirely wrong while every residual looks acceptable.",
               "theorems": "Backward error analysis of substitution; the condition number as an error amplification bound.",
               "artifact": "Spectra v8 numerical kernel, applied retroactively from v0 onward."},
        "es": {"title": "Realidad numérica", "modules": "Épsilon de máquina, normas matriciales inducidas, número de condición y su estimación, error hacia adelante y hacia atrás, cancelación catastrófica, la política de tolerancias del proyecto.",
               "invariant": "Toda comparación numérica declara tolerancia, norma y justificación en términos de ε y del número de condición.",
               "failure": "La matriz de Hilbert: una solución calculada completamente equivocada mientras todos los residuos parecen aceptables.",
               "theorems": "Análisis de error regresivo de la sustitución; el número de condición como cota de amplificación del error.",
               "artifact": "Kernel numérico Spectra v8, aplicado retroactivamente desde v0."},
    },
    {
        "version": "v9", "icon": "eigen",
        "branches": ["eigenvalues-eigenvectors-and-diagonalization"],
        "en": {"title": "Eigenvalues and eigenvectors", "modules": "Invariant directions, characteristic polynomial, power iteration, inverse iteration, the QR algorithm, algebraic and geometric multiplicity, defective matrices.",
               "invariant": "‖Av − λv‖ stays within tolerance; trace(A) equals the sum of eigenvalues; det(A) equals their product; similar matrices share eigenvalues.",
               "failure": "Computing eigenvalues from the characteristic polynomial and watching the roots move under rounding.",
               "theorems": "Existence of an eigenvalue over ℂ; geometric multiplicity ≤ algebraic multiplicity; similarity preserves the spectrum.",
               "artifact": "Spectra v9 eigensolver with convergence and residual reporting."},
        "es": {"title": "Autovalores y autovectores", "modules": "Direcciones invariantes, polinomio característico, power iteration, iteración inversa, algoritmo QR, multiplicidad algebraica y geométrica, matrices defectivas.",
               "invariant": "‖Av − λv‖ se mantiene dentro de la tolerancia; traza(A) es la suma de autovalores; det(A) es su producto; matrices similares comparten autovalores.",
               "failure": "Calcular autovalores desde el polinomio característico y ver moverse las raíces bajo redondeo.",
               "theorems": "Existencia de autovalor sobre ℂ; multiplicidad geométrica ≤ algebraica; la similaridad preserva el espectro.",
               "artifact": "Eigensolver Spectra v9 con reporte de convergencia y residuo."},
    },
    {
        "version": "v10", "icon": "spectrum",
        "branches": ["symmetric-matrices-spectral-theorem-and-quadratic-forms"],
        "en": {"title": "Diagonalization, spectral theorem and quadratic forms", "modules": "Diagonalizability conditions, the spectral theorem for symmetric matrices, orthogonal diagonalization, quadratic forms, definiteness, Cholesky, principal axes.",
               "invariant": "Symmetric implies real eigenvalues and an orthonormal eigenbasis; ‖A − QΛQᵀ‖ within tolerance; Cholesky succeeds exactly when A is positive definite.",
               "failure": "A matrix that is positive definite in exact arithmetic and fails Cholesky after rounding near the definiteness boundary.",
               "theorems": "Spectral theorem for real symmetric matrices; Sylvester's criterion; the Rayleigh quotient variational characterization.",
               "artifact": "Spectra v10 symmetric eigensolver plus a Cholesky definiteness oracle."},
        "es": {"title": "Diagonalización, teorema espectral y formas cuadráticas", "modules": "Condiciones de diagonalizabilidad, teorema espectral para matrices simétricas, diagonalización ortogonal, formas cuadráticas, definitud, Cholesky, ejes principales.",
               "invariant": "Simétrica implica autovalores reales y base ortonormal de autovectores; ‖A − QΛQᵀ‖ dentro de tolerancia; Cholesky tiene éxito exactamente cuando A es definida positiva.",
               "failure": "Una matriz definida positiva en aritmética exacta que falla Cholesky tras redondear cerca del borde de definitud.",
               "theorems": "Teorema espectral para matrices simétricas reales; criterio de Sylvester; caracterización variacional del cociente de Rayleigh.",
               "artifact": "Eigensolver simétrico Spectra v10 más un oráculo de definitud por Cholesky."},
    },
    {
        "version": "v11", "icon": "svd",
        "branches": ["singular-value-decomposition-and-low-rank-structure"],
        "en": {"title": "Singular Value Decomposition", "modules": "SVD from scratch, relation to the eigenvalues of AᵀA and AAᵀ, geometric reading as rotate-scale-rotate, pseudoinverse, numerical rank, the four subspaces from U and V.",
               "invariant": "‖A − UΣVᵀ‖ within tolerance; U and V orthogonal; singular values non-negative and ordered; cond₂(A) = σ_max / σ_min.",
               "failure": "Forming AᵀA explicitly and losing half the digits of the small singular values.",
               "theorems": "Existence of the SVD for every real matrix; the singular values are the square roots of the eigenvalues of AᵀA.",
               "artifact": "Spectra v11 SVD, the single most important technical piece of this atlas."},
        "es": {"title": "Descomposición en Valores Singulares", "modules": "SVD desde cero, relación con los autovalores de AᵀA y AAᵀ, lectura geométrica rotar-escalar-rotar, pseudoinversa, rango numérico, los cuatro subespacios desde U y V.",
               "invariant": "‖A − UΣVᵀ‖ dentro de tolerancia; U y V ortogonales; valores singulares no negativos y ordenados; cond₂(A) = σ_max / σ_min.",
               "failure": "Formar AᵀA explícitamente y perder la mitad de los dígitos de los valores singulares chicos.",
               "theorems": "Existencia de la SVD para toda matriz real; los valores singulares son las raíces de los autovalores de AᵀA.",
               "artifact": "SVD Spectra v11, la pieza técnica más importante de este atlas."},
    },
    {
        "version": "v12", "icon": "compress",
        "branches": ["singular-value-decomposition-and-low-rank-structure"],
        "en": {"title": "Low-rank approximation, PCA and compression", "modules": "Truncated SVD, Eckart-Young, approximation error against k, data centering, PCA through the SVD, explained variance, image compression.",
               "invariant": "‖A − A_k‖₂ = σ_{k+1} exactly, so the truncation error is known before truncating; PCA components are orthonormal.",
               "failure": "Running PCA on uncentered data and recovering the mean as the first component.",
               "theorems": "Eckart-Young-Mirsky theorem for the spectral and Frobenius norms.",
               "artifact": "Spectra v12 low-rank toolkit with an error-versus-k study on a seeded synthetic image."},
        "es": {"title": "Aproximación de rango bajo, PCA y compresión", "modules": "SVD truncada, Eckart-Young, error de aproximación contra k, centrado de datos, PCA vía SVD, varianza explicada, compresión de imágenes.",
               "invariant": "‖A − A_k‖₂ = σ_{k+1} exactamente, así que el error de truncamiento se conoce antes de truncar; las componentes de PCA son ortonormales.",
               "failure": "Correr PCA sobre datos sin centrar y recuperar la media como primera componente.",
               "theorems": "Teorema de Eckart-Young-Mirsky para las normas espectral y de Frobenius.",
               "artifact": "Toolkit de rango bajo Spectra v12 con un estudio de error contra k sobre una imagen sintética con seed."},
    },
    {
        "version": "v13", "icon": "hyperspace",
        "branches": ["high-dimensional-geometry-and-the-failure-of-intuition"],
        "en": {"title": "High-dimensional geometry lab", "modules": "Angle distribution of random vectors against dimension, volume concentration near the shell, distance concentration, nearest-neighbour consequences, Johnson-Lindenstrauss projections.",
               "invariant": "Every claim ships with the seeded experiment that measures it and, where reasonable, the theoretical bound it should match.",
               "failure": "Nearest-neighbour search becoming meaningless once (max − min)/min collapses toward zero.",
               "theorems": "Johnson-Lindenstrauss lemma; concentration of the norm of a random Gaussian vector.",
               "artifact": "Spectra v13 measurement lab: no assertion without a reproducible number."},
        "es": {"title": "Laboratorio de geometría en dimensión alta", "modules": "Distribución de ángulos de vectores aleatorios contra la dimensión, concentración del volumen cerca de la cáscara, concentración de distancias, consecuencias para nearest neighbour, proyecciones Johnson-Lindenstrauss.",
               "invariant": "Cada afirmación viene con el experimento con seed que la mide y, cuando es razonable, la cota teórica que debería cumplir.",
               "failure": "La búsqueda de vecino más cercano volviéndose irrelevante cuando (max − min)/min colapsa hacia cero.",
               "theorems": "Lema de Johnson-Lindenstrauss; concentración de la norma de un vector gaussiano aleatorio.",
               "artifact": "Laboratorio de medición Spectra v13: ninguna afirmación sin un número reproducible."},
    },
    {
        "version": "v14", "icon": "embedding",
        "branches": ["embeddings-similarity-and-semantic-geometry"],
        "en": {"title": "Embedding and semantic retrieval engine", "modules": "Vector store, normalization, cosine and inner-product scoring, exact brute-force search, SVD dimensionality reduction, a random-projection or clustering index, recall@k.",
               "invariant": "Recall@k is always measured against exact search; on normalized vectors cosine ranking and Euclidean ranking agree, and the proof of that equivalence is required.",
               "failure": "An approximate index whose speedup is reported without the recall it cost.",
               "theorems": "Equivalence of cosine and Euclidean ranking on the unit sphere; distortion bounds for random projection.",
               "artifact": "Spectra v14 retrieval engine with zero linear-algebra dependencies. This closes the arc that started the atlas."},
        "es": {"title": "Motor de embeddings y retrieval semántico", "modules": "Vector store, normalización, scoring por coseno y producto interno, búsqueda exacta por fuerza bruta, reducción de dimensionalidad por SVD, índice por proyección aleatoria o clustering, recall@k.",
               "invariant": "Recall@k siempre se mide contra la búsqueda exacta; sobre vectores normalizados el ranking por coseno y el euclídeo coinciden, y se exige la demostración de esa equivalencia.",
               "failure": "Un índice aproximado cuyo speedup se reporta sin el recall que costó.",
               "theorems": "Equivalencia entre ranking coseno y euclídeo sobre la esfera unitaria; cotas de distorsión de la proyección aleatoria.",
               "artifact": "Motor de retrieval Spectra v14 sin ninguna dependencia de álgebra lineal. Cierra el arco que originó el atlas."},
    },
    {
        "version": "v15", "icon": "sparse",
        "branches": ["linear-systems-elimination-and-factorization", "numerical-linear-algebra-stability-and-verification"],
        "en": {"title": "Sparse and large-scale awareness", "modules": "CSR and CSC storage, sparse matrix-vector product, Jacobi and Gauss-Seidel, conjugate gradient for the symmetric positive definite case, Krylov subspaces as a concept.",
               "invariant": "A sparse product agrees with its dense counterpart within tolerance; conjugate gradient decreases the A-norm of the error monotonically.",
               "failure": "Fill-in turning a sparse factorization into a dense one and exhausting memory.",
               "theorems": "Convergence of conjugate gradient in at most n steps in exact arithmetic, and why that guarantee dissolves in floating point.",
               "artifact": "Spectra v15 sparse module, introductory in scope and explicit about it."},
        "es": {"title": "Conciencia de sparse y gran escala", "modules": "Almacenamiento CSR y CSC, producto matriz-vector sparse, Jacobi y Gauss-Seidel, gradiente conjugado para el caso simétrico definido positivo, subespacios de Krylov como concepto.",
               "invariant": "Un producto sparse coincide con su equivalente denso dentro de tolerancia; el gradiente conjugado reduce monótonamente la A-norma del error.",
               "failure": "El fill-in convirtiendo una factorización sparse en densa y agotando la memoria.",
               "theorems": "Convergencia del gradiente conjugado en a lo sumo n pasos en aritmética exacta, y por qué esa garantía se disuelve en punto flotante.",
               "artifact": "Módulo sparse Spectra v15, introductorio en alcance y explícito al respecto."},
    },
    {
        "version": "v16", "icon": "proof",
        "branches": ["numerical-linear-algebra-stability-and-verification", "mathematical-language-notation-and-proof"],
        "en": {"title": "Verification, proof and the bridge forward", "modules": "Full property-based suite over every atlas invariant, differential verification against NumPy and LAPACK, pathological-matrix stability tests, an executable invariant registry, a small set of Lean 4 proofs.",
               "invariant": "Every registered invariant has an executing test; every oracle comparison declares its tolerance and its justification.",
               "failure": "An invariant that only passes because its tolerance was widened until it did.",
               "theorems": "A selected subset formalized in Lean 4, chosen for pedagogical value rather than difficulty.",
               "artifact": "Spectra v16 verification harness and the bridge document toward Mathematics Atlas II: the derivative as the best linear approximation."},
        "es": {"title": "Verificación, demostración y el puente hacia adelante", "modules": "Suite completa de property-based tests sobre todos los invariantes del atlas, verificación diferencial contra NumPy y LAPACK, tests de estabilidad sobre matrices patológicas, registro ejecutable de invariantes, un conjunto chico de demostraciones en Lean 4.",
               "invariant": "Todo invariante registrado tiene un test que corre; toda comparación con oráculo declara su tolerancia y su justificación.",
               "failure": "Un invariante que solo pasa porque se ensanchó su tolerancia hasta que pasó.",
               "theorems": "Un subconjunto seleccionado formalizado en Lean 4, elegido por valor pedagógico y no por dificultad.",
               "artifact": "Harness de verificación Spectra v16 y el documento puente hacia Mathematics Atlas II: la derivada como mejor aproximación lineal."},
    },
]

LEARNING_PATHS = {
    "en": [
        ["Absolute Rebuild", "proof → sets → vector spaces → basis → linear maps", "mathematical-language-notation-and-proof"],
        ["Geometric Core", "transformations → subspaces → determinant → orthogonality → projection", "linear-maps-and-their-matrices"],
        ["Spectral Path", "eigenvalues → diagonalization → spectral theorem → SVD → low-rank", "eigenvalues-eigenvectors-and-diagonalization"],
        ["Embeddings and Retrieval", "inner products → cosine similarity → high-dimensional geometry → SVD → semantic search", "embeddings-similarity-and-semantic-geometry"],
        ["Numerical Engineering", "floating point → conditioning → stability → tolerance → verification", "numerical-linear-algebra-stability-and-verification"],
        ["Proof Practice", "statements → strategies → writing proofs → property tests → Lean", "sets-functions-relations-and-structure"],
    ],
    "es": [
        ["Reconstrucción Absoluta", "demostración → conjuntos → espacios vectoriales → base → transformaciones lineales", "mathematical-language-notation-and-proof"],
        ["Núcleo Geométrico", "transformaciones → subespacios → determinante → ortogonalidad → proyección", "linear-maps-and-their-matrices"],
        ["Ruta Espectral", "autovalores → diagonalización → teorema espectral → SVD → rango bajo", "eigenvalues-eigenvectors-and-diagonalization"],
        ["Embeddings y Retrieval", "productos internos → similaridad coseno → geometría en dimensión alta → SVD → búsqueda semántica", "embeddings-similarity-and-semantic-geometry"],
        ["Ingeniería Numérica", "punto flotante → condicionamiento → estabilidad → tolerancia → verificación", "numerical-linear-algebra-stability-and-verification"],
        ["Práctica de Demostración", "enunciados → estrategias → escribir demostraciones → property tests → Lean", "sets-functions-relations-and-structure"],
    ],
}

# The hero drawing is generated from this matrix. Every number printed in the
# readout is computed from it, not typed by hand. See build_hero_drawing().
HERO_MATRIX = ((3.0, 2.0), (0.0, 1.0))

UI_STRINGS = {
    "en": {
        "brand_sub": "Basis, Transformation & Spectrum",
        "theme_toggle": "Toggle theme",
        "light_mode": "Light",
        "dark_mode": "Dark",
        "atlas_home": "Atlas Home",
        "entry_layer": "Entry Layer",
        "ai_index": "Linear Algebra Index",
        "learning_path": "Learning Path",
        "reference_system": "Reference System",
        "registries": "Registries",
        "overview": "Overview",
        "updated_short": "skeleton",
        "nav_toggle": "Toggle navigation",
        "skip_to_content": "Skip to content",
        "search_placeholder": "Search vectors, bases, transformations, spectra...",
        "bc_home": "Home",
        "bc_ai": "Linear Algebra",
        "min_read": "min read",
        "reading_time_title": "Estimated reading time",
        "updated": "Updated",
        "last_updated_title": "Last updated",
        "on_this_page": "On This Page",
        "on_this_page_aria": "On this page",
        "back_to_top": "Back to top",
        "previous": "Previous",
        "next": "Next",
        "related_notes": "Related notes",
        "lang_switch_aria": "Language",
        "translation_pending": "Translation pending: this page keeps the English canonical source while Spanish navigation remains available.",
        "home_title": "Mathematics Atlas I — Linear Algebra",
        "home_subtitle": "Vectors, Spaces, Transformations and Spectra",
        "home_tagline": "Rebuild from scratch the mathematics your code already runs on.",
        "home_lede": "A curriculum that assumes no mathematics and no patience for hand-waving. Every object arrives through the problem it solves, every theorem arrives with a proof or an honest admission that the proof is deferred, and every result is implemented from the axioms and then broken on purpose in floating point.",
        "home_badge": "PROVED · BUILT · STRESS-TESTED",
        "scheme_aria": "A unit grid and its basis vectors transformed by a two-by-two matrix, showing area scaling, an invariant direction, singular values and a numerical tolerance readout",
        "home_explore": "Start Here",
        "home_playbooks": "Open Spectra roadmap",
        "stat_pages": "Canonical pages",
        "stat_branches": "Branches",
        "stat_milestones": "Spectra milestones",
        "stat_atomic": "Atomic notes implemented",
        "path_eyebrow": "Learning paths",
        "path_h2": "Six routes through the same territory.",
        "path_p": "Start from the language of proof if you are rebuilding from nothing, from transformations if you want the geometry first, from the spectrum if you came for the SVD, or from floating point if you came because a numerical result betrayed you.",
        "prereq_label": "Prerequisites",
        "prereq_copy": "Arithmetic and willingness. That is the honest answer. No calculus, no prior linear algebra, no remembered notation. Programming expertise is assumed and never explained.",
        "path_cta": "Open Start Here",
        "phase_label": "Phase",
        "phase_overview": "Phase page",
        "branch_singular": "branch",
        "branch_plural": "branches",
        "note_singular": "atomic note",
        "note_plural": "atomic notes",
        "branch_explore": "Open branch",
        "branch_notes_suffix": "candidate notes",
        "branch_status": "skeleton ready",
        "featured_label": "Featured note",
        "ref_eyebrow": "Registries",
        "ref_h2": "Notation, theorems, invariants and misconceptions, declared centrally",
        "ref_p": "No symbol is assumed known, no theorem floats without a proof status, no invariant exists without an executable test, and every misconception the atlas dismantles is recorded.",
        "footer_about": "A framework-free bilingual atlas that rebuilds linear algebra from the axioms to a semantic search engine, proving, implementing and stress-testing every step.",
        "footer_start": "Start Here",
        "footer_index": "Full index",
        "landing_title": "Choose your language",
        "landing_sub": "Mathematics Atlas I — Linear Algebra",
        "title_index": "Mathematics Atlas I Index",
        "title_notes": "Branch",
        "tag_Orientation": "Calibrate the map",
        "tag_Language": "Learn to read and to prove",
        "tag_Spaces": "Build the space itself",
        "tag_Maps": "Turn maps into matrices",
        "tag_Structure": "Measure structure and geometry",
        "tag_Spectral": "Find the invariant directions",
        "tag_Applied": "Enter high dimension",
        "tag_Always-on": "Verify everything numerically",
        "intent_Orientation": "Prerequisites, the core distinctions, how to read a definition, how to read a proof, the registries, and the Spectra route.",
        "intent_Language": "Acquire the language before the objects: quantifiers, implication, negation, proof strategies, functions, relations, and the field axioms scalars obey.",
        "intent_Spaces": "Define the vector space from the problem that forces its axioms, then build basis, dimension, coordinates and change of basis.",
        "intent_Maps": "Derive the matrix from the linear map, derive matrix multiplication from composition, and solve systems by elimination and factorization.",
        "intent_Structure": "Extract the structure a map imposes: rank, the four subspaces, oriented volume, orthogonality, projection and least squares.",
        "intent_Spectral": "Find the directions a map leaves alone, prove the spectral theorem, and reach the SVD and low-rank approximation.",
        "intent_Applied": "Measure what actually happens in high dimension, then build the embedding geometry that motivated this atlas.",
        "intent_Always-on": "Apply floating-point reality, conditioning, stability, tolerance policy and executable verification from v0 onward.",
        "continuity_eyebrow": "Independent mathematics atlas",
        "continuity_h2": "Where this atlas ends and the others begin.",
        "continuity_p": "The AI Atlas owns machine learning; nothing here trains a model. Low-Level Atlas I owns IEEE 754 representation; this atlas owns error propagation. The Payments Atlas forbids floating point for money; here floating point is the substrate and the work is to measure it.",
        "continuity_open": "Open atlas",
        "continuity_repo": "Repository",
        "spine_eyebrow": "Spine project",
        "spine_h2": "Spectra Linear Algebra Engine · v0 → v16",
        "spine_p": "A linear algebra engine built from the axioms to embeddings, where every result is proven, computed and stress-tested numerically. Written from scratch in TypeScript with zero linear-algebra dependencies.",
        "spine_cta": "Open Spectra roadmap",
        "roadmap_layer": "Modules",
        "roadmap_branches": "Branches",
        "roadmap_output": "Artifact",
        "roadmap_theorems": "Theorems",
        "roadmap_invariant": "Invariant",
        "roadmap_failure": "Numerical failure mode",
        "roadmap_status": "Planned",
        "thesis_eyebrow": "Core correction",
        "thesis_h2": "A matrix is not a table of numbers.",
        "thesis_p": "A matrix is the representation of a linear transformation in a chosen basis. Change the basis and the same transformation gets a different matrix. Without a declared basis, a grid of numbers means nothing at all. This distinction runs through every branch of the atlas, and Spectra rejects any representation whose basis is not declared.",
        "cycle_eyebrow": "Method",
        "cycle_h2": "Prove it · Build it · Break it",
        "cycle_p": "Understanding is not a feeling. It is the ability to prove the statement, implement it without a library, and then find the input where the implementation stops agreeing with the mathematics.",
        "cycle_prove": "Prove it",
        "cycle_prove_copy": "State the theorem, name every hypothesis, and prove it — or say explicitly that the proof is deferred and to which source. Never pretend.",
        "cycle_build": "Build it",
        "cycle_build_copy": "Implement it from the definitions, with no linear-algebra library. The implementation is not an application; it is the evidence that the definition was understood.",
        "cycle_break": "Break it",
        "cycle_break_copy": "Find the conditioning, the magnitude, or the cancellation where the exact identity stops holding in floating point, and explain why it failed there.",
        "exact_eyebrow": "Two truths at once",
        "exact_h2": "QᵀQ = I is an identity. ‖QᵀQ − I‖ is a measurement.",
        "exact_p": "In exact algebra those two statements are the same. In floating point they are not, and the size of the gap depends on the algorithm and on the condition number. This atlas never collapses one into the other, never compares floats for equality, and never states a tolerance without justifying it in terms of machine epsilon and conditioning.",
        "exact_left": "Exact algebra",
        "exact_right": "Floating point",
        "concept_eyebrow": "Concept map",
        "concept_h2": "How the objects depend on each other",
        "series_eyebrow": "Series",
        "series_h2": "Mathematics Atlas I of a planned series",
        "series_p": "This atlas closes linear algebra, geometry, spectral theory and numerical linear algebra. Calculus, probability and logic are out of scope by decision, not by omission, and are marked wherever they are touched.",
        "stability_eyebrow": "Result status",
        "stability_h2": "A theorem without a proof status is not a theorem here.",
        "stability_p": "Every result carries how it is justified: proved in the atlas, cited to a primary source, or explicitly deferred with a reference. Numerical claims additionally carry a norm, a tolerance and a justification.",
        "status_stable": "PROVED",
        "status_conditional": "CITED",
        "status_experimental": "PROOF DEFERRED",
        "status_fallback": "MEASURED",
    },
    "es": {
        "brand_sub": "Basis, Transformation & Spectrum",
        "theme_toggle": "Cambiar tema",
        "light_mode": "Claro",
        "dark_mode": "Oscuro",
        "atlas_home": "Inicio del Atlas",
        "entry_layer": "Capa de entrada",
        "ai_index": "Índice de Álgebra Lineal",
        "learning_path": "Ruta de aprendizaje",
        "reference_system": "Sistema de referencia",
        "registries": "Registros",
        "overview": "Resumen",
        "updated_short": "skeleton",
        "nav_toggle": "Alternar navegación",
        "skip_to_content": "Saltar al contenido",
        "search_placeholder": "Buscar vectores, bases, transformaciones, espectros...",
        "bc_home": "Inicio",
        "bc_ai": "Álgebra Lineal",
        "min_read": "min de lectura",
        "reading_time_title": "Tiempo estimado de lectura",
        "updated": "Actualizado",
        "last_updated_title": "Última actualización",
        "on_this_page": "En esta página",
        "on_this_page_aria": "En esta página",
        "back_to_top": "Volver arriba",
        "previous": "Anterior",
        "next": "Siguiente",
        "related_notes": "Notas relacionadas",
        "lang_switch_aria": "Idioma",
        "translation_pending": "Traducción pendiente: esta página conserva la fuente canónica en inglés mientras la navegación en español sigue disponible.",
        "home_title": "Mathematics Atlas I — Álgebra Lineal",
        "home_subtitle": "Vectores, Espacios, Transformaciones y Espectros",
        "home_tagline": "Reconstruí desde cero las matemáticas sobre las que ya corre tu código.",
        "home_lede": "Un currículum que no asume ninguna matemática y ninguna paciencia para el hand-waving. Cada objeto llega por el problema que resuelve, cada teorema llega con su demostración o con la admisión honesta de que se difiere, y cada resultado se implementa desde los axiomas y después se rompe a propósito en punto flotante.",
        "home_badge": "DEMOSTRADO · CONSTRUIDO · PUESTO A PRUEBA",
        "scheme_aria": "Una grilla unitaria y sus vectores base transformados por una matriz de dos por dos, mostrando escalado de área, una dirección invariante, valores singulares y una lectura de tolerancia numérica",
        "home_explore": "Empezar acá",
        "home_playbooks": "Abrir roadmap de Spectra",
        "stat_pages": "Páginas canónicas",
        "stat_branches": "Ramas",
        "stat_milestones": "Hitos de Spectra",
        "stat_atomic": "Notas atómicas implementadas",
        "path_eyebrow": "Rutas de aprendizaje",
        "path_h2": "Seis recorridos por el mismo territorio.",
        "path_p": "Empezá por el lenguaje de la demostración si estás reconstruyendo desde cero, por las transformaciones si querés la geometría primero, por el espectro si viniste por la SVD, o por el punto flotante si viniste porque un resultado numérico te traicionó.",
        "prereq_label": "Prerrequisitos",
        "prereq_copy": "Aritmética y disposición. Esa es la respuesta honesta. Sin cálculo, sin álgebra lineal previa, sin notación recordada. La experiencia en programación se asume y nunca se explica.",
        "path_cta": "Abrir Empezá por Acá",
        "phase_label": "Fase",
        "phase_overview": "Página de fase",
        "branch_singular": "rama",
        "branch_plural": "ramas",
        "note_singular": "nota atómica",
        "note_plural": "notas atómicas",
        "branch_explore": "Abrir rama",
        "branch_notes_suffix": "notas candidatas",
        "branch_status": "skeleton listo",
        "featured_label": "Nota destacada",
        "ref_eyebrow": "Registros",
        "ref_h2": "Notación, teoremas, invariantes y misconceptions, declarados centralmente",
        "ref_p": "Ningún símbolo se asume conocido, ningún teorema flota sin estado de demostración, ningún invariante existe sin un test ejecutable, y cada misconception que el atlas desarma queda registrada.",
        "footer_about": "Un atlas bilingüe y sin framework que reconstruye el álgebra lineal desde los axiomas hasta un motor de búsqueda semántica, demostrando, implementando y sometiendo a estrés cada paso.",
        "footer_start": "Empezar acá",
        "footer_index": "Índice completo",
        "landing_title": "Elegí tu idioma",
        "landing_sub": "Mathematics Atlas I — Álgebra Lineal",
        "title_index": "Índice de Mathematics Atlas I",
        "title_notes": "Rama",
        "tag_Orientation": "Calibrar el mapa",
        "tag_Language": "Aprender a leer y a demostrar",
        "tag_Spaces": "Construir el espacio",
        "tag_Maps": "Convertir transformaciones en matrices",
        "tag_Structure": "Medir estructura y geometría",
        "tag_Spectral": "Encontrar las direcciones invariantes",
        "tag_Applied": "Entrar en dimensión alta",
        "tag_Always-on": "Verificar todo numéricamente",
        "intent_Orientation": "Prerrequisitos, las distinciones centrales, cómo leer una definición, cómo leer una demostración, los registros y la ruta de Spectra.",
        "intent_Language": "Adquirir el lenguaje antes que los objetos: cuantificadores, implicación, negación, estrategias de demostración, funciones, relaciones y los axiomas de campo que obedecen los escalares.",
        "intent_Spaces": "Definir el espacio vectorial desde el problema que fuerza sus axiomas, y después construir base, dimensión, coordenadas y cambio de base.",
        "intent_Maps": "Derivar la matriz desde la transformación lineal, derivar el producto de matrices desde la composición, y resolver sistemas por eliminación y factorización.",
        "intent_Structure": "Extraer la estructura que impone una transformación: rango, los cuatro subespacios, volumen orientado, ortogonalidad, proyección y mínimos cuadrados.",
        "intent_Spectral": "Encontrar las direcciones que una transformación deja quietas, demostrar el teorema espectral, y llegar a la SVD y a la aproximación de rango bajo.",
        "intent_Applied": "Medir qué pasa realmente en dimensión alta, y después construir la geometría de embeddings que motivó este atlas.",
        "intent_Always-on": "Aplicar realidad de punto flotante, condicionamiento, estabilidad, política de tolerancias y verificación ejecutable desde v0.",
        "continuity_eyebrow": "Atlas independiente de matemática",
        "continuity_h2": "Dónde termina este atlas y dónde empiezan los otros.",
        "continuity_p": "El AI Atlas es dueño del machine learning; acá no se entrena ningún modelo. Low-Level Atlas I es dueño de la representación IEEE 754; este atlas es dueño de la propagación del error. El Payments Atlas prohíbe el punto flotante para dinero; acá el punto flotante es el sustrato y el trabajo es medirlo.",
        "continuity_open": "Abrir atlas",
        "continuity_repo": "Repositorio",
        "spine_eyebrow": "Proyecto vertebrador",
        "spine_h2": "Spectra Linear Algebra Engine · v0 → v16",
        "spine_p": "Un motor de álgebra lineal construido desde los axiomas hasta los embeddings, donde cada resultado se demuestra, se computa y se somete a estrés numérico. Escrito desde cero en TypeScript, sin ninguna dependencia de álgebra lineal.",
        "spine_cta": "Abrir roadmap de Spectra",
        "roadmap_layer": "Módulos",
        "roadmap_branches": "Ramas",
        "roadmap_output": "Artefacto",
        "roadmap_theorems": "Teoremas",
        "roadmap_invariant": "Invariante",
        "roadmap_failure": "Modo de fallo numérico",
        "roadmap_status": "Planificado",
        "thesis_eyebrow": "Corrección central",
        "thesis_h2": "Una matriz no es una tabla de números.",
        "thesis_p": "Una matriz es la representación de una transformación lineal en una base elegida. Cambiá la base y la misma transformación recibe otra matriz. Sin base declarada, una grilla de números no significa absolutamente nada. Esta distinción atraviesa todas las ramas del atlas, y Spectra rechaza cualquier representación cuya base no esté declarada.",
        "cycle_eyebrow": "Método",
        "cycle_h2": "Demostralo · Construilo · Rompelo",
        "cycle_p": "Entender no es una sensación. Es poder demostrar el enunciado, implementarlo sin librería, y después encontrar la entrada donde la implementación deja de coincidir con la matemática.",
        "cycle_prove": "Demostralo",
        "cycle_prove_copy": "Enunciá el teorema, nombrá cada hipótesis y demostralo, o decí explícitamente que la demostración se difiere y hacia qué fuente. Nunca fingir.",
        "cycle_build": "Construilo",
        "cycle_build_copy": "Implementalo desde las definiciones, sin librería de álgebra lineal. La implementación no es una aplicación: es la evidencia de que la definición se entendió.",
        "cycle_break": "Rompelo",
        "cycle_break_copy": "Encontrá el condicionamiento, la magnitud o la cancelación donde la identidad exacta deja de valer en punto flotante, y explicá por qué falló ahí.",
        "exact_eyebrow": "Dos verdades a la vez",
        "exact_h2": "QᵀQ = I es una identidad. ‖QᵀQ − I‖ es una medición.",
        "exact_p": "En álgebra exacta esos dos enunciados son lo mismo. En punto flotante no lo son, y el tamaño de la brecha depende del algoritmo y del número de condición. Este atlas nunca colapsa uno en el otro, nunca compara floats por igualdad, y nunca declara una tolerancia sin justificarla en términos de épsilon de máquina y condicionamiento.",
        "exact_left": "Álgebra exacta",
        "exact_right": "Punto flotante",
        "concept_eyebrow": "Mapa conceptual",
        "concept_h2": "Cómo dependen los objetos entre sí",
        "series_eyebrow": "Serie",
        "series_h2": "Mathematics Atlas I de una serie planificada",
        "series_p": "Este atlas cierra álgebra lineal, geometría, teoría espectral y álgebra lineal numérica. Cálculo, probabilidad y lógica quedan fuera de alcance por decisión y no por omisión, y están marcados donde se los roza.",
        "stability_eyebrow": "Estado del resultado",
        "stability_h2": "Un teorema sin estado de demostración no es un teorema acá.",
        "stability_p": "Cada resultado carga cómo se justifica: demostrado en el atlas, citado a una fuente primaria, o explícitamente diferido con referencia. Las afirmaciones numéricas además cargan norma, tolerancia y justificación.",
        "status_stable": "DEMOSTRADO",
        "status_conditional": "CITADO",
        "status_experimental": "DEMOSTRACIÓN DIFERIDA",
        "status_fallback": "MEDIDO",
    },
}

FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)
WIKILINK_RE = re.compile(r"\[\[([^\]\|]+)(?:\|([^\]]+))?\]\]")
MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
TAG_RE = re.compile(r"(?<!\w)#([A-Za-z][A-Za-z0-9_\-/]*)")


@dataclass
class Note:
    section: str
    rel_path: Path
    title: str
    slug: str
    body_md: str
    tags: list[str] = field(default_factory=list)
    frontmatter: dict = field(default_factory=dict)
    source_path: Path | None = None
    content_locale: str = DEFAULT_LOCALE
    is_fallback: bool = False

    @property
    def out_path(self) -> Path:
        return OUT / CURRENT_LOCALE / self.rel_path.with_suffix(".html")

    @property
    def url(self) -> str:
        return self.rel_path.with_suffix(".html").as_posix()


def t(key: str) -> str:
    loc = UI_STRINGS.get(CURRENT_LOCALE, UI_STRINGS[DEFAULT_LOCALE])
    return loc.get(key, UI_STRINGS[DEFAULT_LOCALE].get(key, key))


def parse_scalar(value: str):
    value = value.strip()
    if not value:
        return ""
    if value.startswith("[") and value.endswith("]"):
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [parse_scalar(part.strip()) for part in inner.split(",")]
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        return value[1:-1]
    if value.lower() in {"true", "false"}:
        return value.lower() == "true"
    return value


def parse_frontmatter(raw: str) -> tuple[dict, str]:
    m = FRONTMATTER_RE.match(raw)
    if not m:
        return {}, raw
    fm: dict = {}
    current_key: str | None = None
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            fm.setdefault(current_key, []).append(parse_scalar(line[4:]))
            continue
        if ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            key = key.strip()
            if value.strip():
                fm[key] = parse_scalar(value)
                current_key = None
            else:
                fm[key] = []
                current_key = key
    return fm, raw[m.end():]


def title_from_markdown(body: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
    if m:
        return strip_markdown_inline(m.group(1)).strip()
    return fallback


_TITLE_CACHE: dict[tuple[str, str], str] = {}


def display_title(note: Note) -> str:
    """Locale-aware title for navigation elements rendered from canonical notes."""
    if CURRENT_LOCALE == DEFAULT_LOCALE:
        return note.title
    key = (CURRENT_LOCALE, note.rel_path.as_posix())
    if key in _TITLE_CACHE:
        return _TITLE_CACHE[key]
    overlay = CONTENT_ROOT / CURRENT_LOCALE / note.rel_path
    title = note.title
    if overlay.exists():
        fm, body = parse_frontmatter(overlay.read_text(encoding="utf-8"))
        stale = str(fm.get("translation", "")).strip().lower() == "stale"
        draft = fm.get("draft") is True or str(fm.get("draft", "")).strip().lower() == "true"
        if body.strip() and not stale and not draft:
            title = str(fm.get("title") or title_from_markdown(body, note.title))
    _TITLE_CACHE[key] = title
    return title


def load_note(path: Path) -> Note:
    raw = path.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(raw)
    rel = path.relative_to(CANONICAL_CONTENT)
    title = str(fm.get("title") or title_from_markdown(body, path.stem.replace("-", " ").title()))
    tags = fm.get("tags") or []
    if isinstance(tags, str):
        tags = [tags]
    return Note(
        section=rel.parts[0] if rel.parts else "",
        rel_path=rel,
        title=title,
        slug=path.stem,
        body_md=body,
        tags=[str(tag).lstrip("#") for tag in tags],
        frontmatter=fm,
        source_path=path,
    )


def is_draft(note: Note) -> bool:
    value = note.frontmatter.get("draft")
    return value is True or str(value).strip().lower() == "true"


def load_notes() -> list[Note]:
    root = CANONICAL_CONTENT / SECTION
    if not root.exists():
        print(f"[error] missing content root: {root}", file=sys.stderr)
        return []
    notes = [load_note(path) for path in sorted(root.rglob("*.md"))]
    published = [n for n in notes if not is_draft(n)]
    drafts = len(notes) - len(published)
    if drafts:
        print(f"[info] skipped {drafts} draft note(s).", file=sys.stderr)
    return published


def loc_root() -> Path:
    return OUT / CURRENT_LOCALE


def branch_slug(note: Note | None) -> str:
    if note and len(note.rel_path.parts) >= 3 and note.rel_path.parts[0] == SECTION:
        return note.rel_path.parts[1]
    return ""


def page_kind(note: Note) -> str:
    branch = branch_slug(note)
    if note.slug.endswith("-registry"):
        return "registry"
    if note.rel_path.name == "index.md":
        return "index"
    if note.slug.startswith("phase-"):
        return "phase"
    if note.slug in {"start-here", "must-know"}:
        return "entry"
    if branch == "numerical-linear-algebra-stability-and-verification":
        return "playbook"
    return "concept"


def branch_group(slug: str) -> str:
    return BRANCHES.get(slug, {}).get("group", "Always-on")


def group_label(group: str) -> str:
    return GROUP_LABELS.get(CURRENT_LOCALE, GROUP_LABELS[DEFAULT_LOCALE]).get(group, group)


def branch_label(slug: str) -> str:
    if CURRENT_LOCALE == "es" and slug in BRANCHES_ES:
        return BRANCHES_ES[slug]["label"]
    return BRANCHES.get(slug, {}).get("label", slug.replace("-", " ").title())


def branch_summary(slug: str) -> str:
    if CURRENT_LOCALE == "es" and slug in BRANCHES_ES:
        return BRANCHES_ES[slug]["summary"]
    return BRANCHES.get(slug, {}).get("summary", "")


def branch_accent(slug: str) -> str:
    return BRANCHES.get(slug, {}).get("accent", "cyan")


def build_slug_index(notes: list[Note]) -> tuple[dict[str, list[Note]], dict[str, Note]]:
    by_slug: dict[str, list[Note]] = {}
    by_path: dict[str, Note] = {}
    for note in notes:
        for key in {note.slug, note.slug.lower(), slugify(note.title)}:
            by_slug.setdefault(key, []).append(note)
        path_key = note.rel_path.with_suffix("").as_posix()
        by_path[path_key] = note
        by_path[path_key.lower()] = note
    return by_slug, by_path


def resolve_link(raw: str, source: Note, by_slug: dict[str, list[Note]], by_path: dict[str, Note]) -> Note | None:
    raw = raw.strip().removesuffix(".md")
    if "/" in raw:
        return by_path.get(raw.strip("/")) or by_path.get(raw.strip("/").lower())
    candidates = by_slug.get(raw) or by_slug.get(raw.lower()) or by_slug.get(slugify(raw))
    if not candidates:
        return None
    unique: list[Note] = []
    seen: set[str] = set()
    for candidate in candidates:
        key = candidate.rel_path.as_posix()
        if key not in seen:
            unique.append(candidate)
            seen.add(key)
    if len(unique) == 1:
        return unique[0]
    source_folder = source.rel_path.parent.as_posix()
    for candidate in unique:
        if candidate.rel_path.parent.as_posix() == source_folder:
            return candidate
    for candidate in unique:
        if candidate.section == source.section:
            return candidate
    # Ambiguous short slugs are errors. Full topic paths are the canonical form.
    return None


def rewrite_links(md_text: str, note: Note, by_slug: dict[str, list[Note]], by_path: dict[str, Note]) -> str:
    here = (loc_root() / note.rel_path).parent

    def rel_href(target: Note) -> str:
        return os.path.relpath(loc_root() / target.rel_path.with_suffix(".html"), here)

    def wikilink_sub(match: re.Match) -> str:
        target_raw = match.group(1).strip()
        label = (match.group(2) or target_raw.split("/")[-1]).strip()
        target_ref, _, anchor = target_raw.partition("#")
        target = resolve_link(target_ref, note, by_slug, by_path)
        if not target:
            return f'<span class="unresolved-link" title="Unresolved: {html.escape(target_ref)}">{html.escape(label)}</span>'
        href = rel_href(target)
        if anchor:
            href += "#" + slugify(anchor)
        return f"[{label}]({href})"

    def mdlink_sub(match: re.Match) -> str:
        label = match.group(1)
        href = match.group(2).strip()
        if href.startswith(("http://", "https://", "mailto:", "#", "/")):
            return match.group(0)
        if href.endswith(".md") or ".md#" in href:
            return f"[{label}]({href.replace('.md#', '.html#').replace('.md', '.html')})"
        return match.group(0)

    def rewrite_segment(segment: str) -> str:
        return MD_LINK_RE.sub(mdlink_sub, WIKILINK_RE.sub(wikilink_sub, segment))

    # Examples will contain literal wikilink and Markdown syntax. Never rewrite
    # fenced code; only prose segments participate in link resolution.
    parts = re.split(r"(^```[^\n]*\n.*?^```\s*$)", md_text, flags=re.MULTILINE | re.DOTALL)
    return "".join(part if index % 2 else rewrite_segment(part) for index, part in enumerate(parts))


def localized_note(note: Note) -> tuple[Note, bool]:
    if CURRENT_LOCALE == DEFAULT_LOCALE:
        return note, False
    overlay = CONTENT_ROOT / CURRENT_LOCALE / note.rel_path
    if not overlay.exists():
        return Note(
            section=note.section,
            rel_path=note.rel_path,
            title=note.title,
            slug=note.slug,
            body_md=note.body_md,
            tags=note.tags,
            frontmatter=dict(note.frontmatter),
            source_path=note.source_path,
            content_locale=DEFAULT_LOCALE,
            is_fallback=True,
        ), True
    fm, body = parse_frontmatter(overlay.read_text(encoding="utf-8"))
    overlay_draft = fm.get("draft") is True or str(fm.get("draft", "")).strip().lower() == "true"
    if str(fm.get("translation", "")).strip().lower() == "stale" or overlay_draft or not body.strip():
        return Note(
            section=note.section, rel_path=note.rel_path, title=note.title,
            slug=note.slug, body_md=note.body_md, tags=note.tags,
            frontmatter=dict(note.frontmatter), source_path=note.source_path,
            content_locale=DEFAULT_LOCALE, is_fallback=True,
        ), True
    merged = dict(note.frontmatter)
    merged.update(fm)
    title = str(merged.get("title") or title_from_markdown(body, note.title))
    return Note(
        section=note.section,
        rel_path=note.rel_path,
        title=title,
        slug=note.slug,
        body_md=body,
        tags=note.tags,
        frontmatter=merged,
        source_path=overlay,
        content_locale=CURRENT_LOCALE,
    ), False


def display_description(note: Note) -> str:
    localized, _ = localized_note(note)
    return note_description(localized)


def build_sidebar_tree(notes: list[Note]) -> dict[str, dict[str, list[Note]]]:
    tree: dict[str, dict[str, list[Note]]] = {}
    for note in notes:
        sub = "/".join(note.rel_path.parts[1:-1])
        tree.setdefault(note.section, {}).setdefault(sub, []).append(note)
    for section in tree:
        for sub in tree[section]:
            tree[section][sub].sort(key=lambda n: (int(n.frontmatter.get("order", 99)) if str(n.frontmatter.get("order", "")).isdigit() else 99, n.slug != "index", n.title.lower()))
    return tree


def branch_notes(tree: dict[str, dict[str, list[Note]]], slug: str) -> list[Note]:
    return tree.get(SECTION, {}).get(slug, [])


def branch_note_count(tree: dict[str, dict[str, list[Note]]], slug: str) -> int:
    return sum(1 for note in branch_notes(tree, slug) if note.slug != "index")


def relpath_from(note: Note | None, target: Path) -> str:
    here = (loc_root() / note.rel_path).parent if note else loc_root()
    return os.path.relpath(target, here)


def render_sidebar(tree: dict[str, dict[str, list[Note]]], current: Note | None) -> str:
    home_href = relpath_from(current, loc_root() / "index.html")
    brand_mark_href = relpath_from(current, OUT / "favicon.svg")
    current_branch = branch_slug(current)
    current_group = branch_group(current_branch) if current_branch else ""
    section_root = tree.get(SECTION, {}).get("", [])
    root_by_slug = {n.slug: n for n in section_root}
    entry_notes = [root_by_slug[s] for s in ("index", "start-here", "must-know") if s in root_by_slug]
    registry_notes = [n for n in section_root if n.slug.endswith("-registry") or n.slug == "spectra-roadmap"]

    lines = ['<nav class="sidebar" id="primary-sidebar" aria-label="Primary navigation">']
    lines.append(
        '<div class="sidebar-head">'
        f'<a class="sidebar-brand" href="{html.escape(home_href)}"><img class="brand-icon brand-mark" src="{html.escape(brand_mark_href)}" width="38" height="38" alt="">'
        f'<span class="brand-text"><span class="brand-title">{html.escape(SITE_NAME)}</span><span class="brand-sub">{html.escape(t("brand_sub"))}</span></span></a>'
        f'<button class="theme-toggle" id="theme-toggle" type="button" aria-pressed="false" aria-label="{html.escape(t("theme_toggle"))}">'
        f'<span class="label-light">{icon_svg("sun")} {html.escape(t("light_mode"))}</span>'
        f'<span class="label-dark">{icon_svg("moon")} {html.escape(t("dark_mode"))}</span>'
        '<span class="toggle-pill"></span></button>'
        '</div>'
    )
    lines.append('<div class="sidebar-body">')
    lines.append(f'<a class="sidebar-home" href="{html.escape(home_href)}">{icon_svg("home")}<span>{html.escape(t("atlas_home"))}</span></a>')

    if entry_notes:
        lines.append(f'<section class="sidebar-section"><h3>{html.escape(t("entry_layer"))}</h3>')
        for note in entry_notes:
            label = t("ai_index") if note.slug == "index" else display_title(note)
            lines.append(render_sidebar_link(note, current, label=label))
        lines.append("</section>")

    lines.append(f'<section class="sidebar-section"><h3>{html.escape(t("learning_path"))}</h3>')
    for phase in PHASES:
        group = phase["key"]
        branches = [slug for slug in BRANCHES if branch_group(slug) == group and branch_notes(tree, slug)]
        phase_note = root_by_slug.get(Path(str(phase["href"])).stem)
        if not branches and not phase_note:
            continue
        count = len(branches)
        is_current_phase = bool(current and phase_note and current.rel_path == phase_note.rel_path)
        open_attr = " open" if (group == current_group and current_branch) or is_current_phase else ""
        count_html = f'<span class="count">{count}</span>' if count else ""
        lines.append(
            f'<details class="nav-group"{open_attr}><summary>'
            f'<span class="nav-summary-left">{icon_svg(str(phase["icon"]), "sec-ico")}<span><span class="phase-num">{html.escape(str(phase["num"]))}</span>{html.escape(group_label(group))}</span></span>'
            f'<span class="nav-summary-right">{count_html}{icon_svg("chevron", "chev")}</span>'
            '</summary><div class="nav-children">'
        )
        if phase_note:
            phase_href = relpath_from(current, loc_root() / phase_note.rel_path.with_suffix(".html"))
            phase_active = " active" if is_current_phase else ""
            lines.append(f'<a class="nav-leaf nav-leaf-overview{phase_active}" href="{html.escape(phase_href)}">{html.escape(t("phase_overview"))}</a>')
        for slug in branches:
            notes = branch_notes(tree, slug)
            index_note = next((n for n in notes if n.slug == "index"), notes[0])
            leaves = [n for n in notes if n.slug != "index"]
            active = " active" if current_branch == slug else ""
            open_branch = " open" if current_branch == slug else ""
            lines.append(
                f'<details class="nav-branch accent-{html.escape(branch_accent(slug))}{active}"{open_branch}>'
                '<summary>'
                f'<span class="nav-summary-left">{icon_svg(BRANCHES[slug]["icon"], "branch-ico")}<span>{html.escape(branch_label(slug))}</span></span>'
                f'<span class="nav-summary-right"><span class="count">~{int(BRANCHES[slug].get("planned_notes", 0))}</span>{icon_svg("chevron", "chev")}</span>'
                '</summary><div class="nav-leaves">'
            )
            overview_href = relpath_from(current, loc_root() / index_note.rel_path.with_suffix(".html"))
            overview_active = " active" if current and current.rel_path == index_note.rel_path else ""
            lines.append(f'<a class="nav-leaf nav-leaf-overview{overview_active}" href="{html.escape(overview_href)}">{html.escape(t("overview"))}</a>')
            for leaf in leaves:
                href = relpath_from(current, loc_root() / leaf.rel_path.with_suffix(".html"))
                leaf_active = " active" if current and current.rel_path == leaf.rel_path else ""
                leaf_title = display_title(leaf)
                visible = leaf_title if len(leaf_title) < 58 else leaf_title[:55] + "..."
                lines.append(f'<a class="nav-leaf{leaf_active}" href="{html.escape(href)}" title="{html.escape(leaf_title)}">{html.escape(visible)}</a>')
            lines.append("</div></details>")
        lines.append("</div></details>")
    lines.append("</section>")

    if registry_notes:
        open_attr = " open" if current and page_kind(current) == "registry" else ""
        lines.append(f'<section class="sidebar-section"><h3>{html.escape(t("reference_system"))}</h3>')
        lines.append(
            f'<details class="nav-group"{open_attr}><summary>'
            f'<span class="nav-summary-left">{icon_svg("database", "sec-ico")}<span>{html.escape(t("registries"))}</span></span>'
            f'<span class="nav-summary-right"><span class="count">{len(registry_notes)}</span>{icon_svg("chevron", "chev")}</span>'
            '</summary><div class="nav-children">'
        )
        for note in registry_notes:
            lines.append(render_sidebar_link(note, current, extra_class="nav-child"))
        lines.append("</div></details></section>")

    lines.append("</div>")
    lines.append(f'<div class="sidebar-footer"><span>{html.escape(t("updated_short"))}</span><span>v0 · map</span></div>')
    lines.append("</nav>")
    return "\n".join(lines)


def render_sidebar_link(note: Note, current: Note | None, label: str | None = None, extra_class: str = "sidebar-link") -> str:
    href = relpath_from(current, loc_root() / note.rel_path.with_suffix(".html"))
    active = " active" if current and current.rel_path == note.rel_path else ""
    return f'<a class="{extra_class} kind-{page_kind(note)}{active}" href="{html.escape(href)}">{html.escape(label or display_title(note))}</a>'


def breadcrumb_html(note: Note) -> str:
    crumbs = [f'<a href="{html.escape(relpath_from(note, loc_root() / "index.html"))}">{html.escape(t("bc_home"))}</a>']
    ai_index = loc_root() / SECTION / "index.html"
    crumbs.append(f'<a href="{html.escape(relpath_from(note, ai_index))}">{html.escape(t("bc_ai"))}</a>')
    slug = branch_slug(note)
    if slug:
        branch_index = loc_root() / SECTION / slug / "index.html"
        if page_kind(note) == "index":
            crumbs.append(f'<span>{html.escape(branch_label(slug))}</span>')
        else:
            crumbs.append(f'<a href="{html.escape(relpath_from(note, branch_index))}">{html.escape(branch_label(slug))}</a>')
    if not (slug and page_kind(note) == "index"):
        crumbs.append(f'<span>{html.escape(note.title)}</span>')
    return '<nav class="breadcrumbs" aria-label="Breadcrumb">' + '<span class="sep">/</span>'.join(crumbs) + "</nav>"


def reading_time_minutes(note: Note) -> int:
    if page_kind(note) in {"index", "registry"}:
        return 0
    text = strip_markdown(note.body_md)
    words = len(re.findall(r"\w+", text))
    return max(1, round(words / 220))


def note_last_modified(note: Note) -> str:
    if isinstance(note.frontmatter.get("updated"), str):
        return str(note.frontmatter["updated"])
    try:
        return date.fromtimestamp((note.source_path or (CANONICAL_CONTENT / note.rel_path)).stat().st_mtime).isoformat()
    except OSError:
        return date.today().isoformat()


def page_meta_html(note: Note) -> str:
    chips = [f'<span class="meta-chip">{html.escape(page_kind(note))}</span>']
    if note.is_fallback:
        chips.append('<span class="meta-chip status-fallback">EN fallback</span>')
    slug = branch_slug(note)
    if slug:
        chips.append(f'<span class="meta-chip accent-{html.escape(branch_accent(slug))}">{html.escape(branch_label(slug))}</span>')
    minutes = reading_time_minutes(note)
    if minutes:
        chips.append(f'<span class="meta-chip" title="{html.escape(t("reading_time_title"))}">~{minutes} {html.escape(t("min_read"))}</span>')
    if page_kind(note) not in {"index"}:
        chips.append(f'<span class="meta-chip" title="{html.escape(t("last_updated_title"))}">{html.escape(t("updated"))} {html.escape(note_last_modified(note))}</span>')
    chips.extend(f'<span class="meta-chip tag">#{html.escape(tag)}</span>' for tag in note.tags)
    return '<div class="page-meta">' + "".join(chips) + "</div>"


def extract_toc(html_body: str) -> list[tuple[int, str, str]]:
    headings = []
    for m in re.finditer(r'<h([23]) id="([^"]+)">(.*?)</h\1>', html_body, re.DOTALL):
        label = html.unescape(strip_html(m.group(3))).strip()
        if label:
            headings.append((int(m.group(1)), m.group(2), label))
    return headings[:18]


def render_toc(html_body: str) -> str:
    headings = extract_toc(html_body)
    if not headings:
        return ""
    lines = [f'<aside class="toc" aria-label="{html.escape(t("on_this_page_aria"))}"><div class="toc-inner"><h2>{html.escape(t("on_this_page"))}</h2>']
    for level, anchor, label in headings:
        lines.append(f'<a class="toc-level-{level}" href="#{html.escape(anchor)}">{html.escape(label)}</a>')
    lines.append(f'<a class="back-to-top" href="#top">{html.escape(t("back_to_top"))}</a></div></aside>')
    return "\n".join(lines)


def root_asset(root_href: str, asset_path: str) -> str:
    return f"{root_href.rstrip('/')}/{asset_path.lstrip('/')}" if root_href not in {"", "."} else asset_path.lstrip("/")


def absolute_site_url(path: str) -> str:
    return f"{SITE_URL}/{path.lstrip('/')}"


def locale_url(note: Note, loc: str) -> str:
    if note.section == "" and note.rel_path == Path("index.md"):
        return f"{SITE_URL}/{loc}/"
    return f"{SITE_URL}/{loc}/{note.url}"


def has_real_translation(note: Note, loc: str) -> bool:
    if loc == DEFAULT_LOCALE or note.section == "":
        return True
    overlay = CONTENT_ROOT / loc / note.rel_path
    if not overlay.exists():
        return False
    fm, body = parse_frontmatter(overlay.read_text(encoding="utf-8"))
    draft = fm.get("draft") is True or str(fm.get("draft", "")).strip().lower() == "true"
    return bool(body.strip()) and not draft and str(fm.get("translation", "")).strip().lower() != "stale"


def canonical_url(note: Note) -> str:
    locale = DEFAULT_LOCALE if note.is_fallback else CURRENT_LOCALE
    return locale_url(note, locale)


def site_description() -> str:
    return SITE_DESCRIPTION_ES if CURRENT_LOCALE == "es" else SITE_DESCRIPTION


def page_title(note: Note) -> str:
    slug = branch_slug(note)
    if note.section == "" and note.rel_path == Path("index.md"):
        return f"{t('home_title')} | {t('home_subtitle')}"
    if note.rel_path == Path(f"{SECTION}/index.md"):
        return f"{t('title_index')} | {SITE_NAME}"
    if page_kind(note) == "index" and slug:
        return f"{t('title_notes')}: {branch_label(slug)} | {SITE_NAME}"
    if slug:
        return f"{note.title} - {branch_label(slug)} | {SITE_NAME}"
    return f"{note.title} | {SITE_NAME}"


def note_description(note: Note) -> str:
    for key in ("description", "summary"):
        if isinstance(note.frontmatter.get(key), str) and note.frontmatter[key].strip():
            return truncate(strip_html(str(note.frontmatter[key])))
    if note.section == "" and note.rel_path == Path("index.md"):
        return site_description()
    slug = branch_slug(note)
    if page_kind(note) == "index" and slug:
        return truncate(branch_summary(slug))
    paragraph = first_content_paragraph(note.body_md)
    if paragraph:
        return truncate(paragraph)
    return site_description()


def page_keywords(note: Note) -> list[str]:
    values = list(SITE_KEYWORDS)
    slug = branch_slug(note)
    if slug:
        values.append(branch_label(slug))
    values.append(note.title)
    values.extend(note.tags)
    seen: set[str] = set()
    result = []
    for value in values:
        key = str(value).lower()
        if key not in seen:
            seen.add(key)
            result.append(str(value))
    return result[:14]


def breadcrumb_items(note: Note) -> list[tuple[str, str]]:
    canonical_locale = DEFAULT_LOCALE if note.is_fallback else CURRENT_LOCALE
    items = [(t("bc_home"), f"{SITE_URL}/{canonical_locale}/")]
    if note.section:
        items.append((t("bc_ai"), f"{SITE_URL}/{canonical_locale}/{SECTION}/index.html"))
    slug = branch_slug(note)
    if slug:
        branch_url = f"{SITE_URL}/{canonical_locale}/{SECTION}/{slug}/index.html"
        if page_kind(note) == "index":
            items.append((branch_label(slug), branch_url))
        else:
            items.append((branch_label(slug), branch_url))
    if not (note.section == "" and note.rel_path == Path("index.md")) and not (slug and page_kind(note) == "index"):
        items.append((note.title, canonical_url(note)))
    return items


def json_ld_for(note: Note) -> str:
    canonical = canonical_url(note)
    site = {"@type": "WebSite", "@id": SITE_URL + "/#website", "name": SITE_NAME, "url": SITE_URL + "/"}
    author = {"@type": "Person", "@id": SITE_URL + "/#author", "name": SITE_AUTHOR}
    page_type = "WebSite" if note.section == "" else "CollectionPage" if page_kind(note) == "index" else "TechArticle"
    page = {
        "@context": "https://schema.org",
        "@type": page_type,
        "@id": canonical + ("#website" if page_type == "WebSite" else "#page"),
        "name": page_title(note),
        "headline": note.title,
        "description": note_description(note),
        "url": canonical,
        "inLanguage": note.content_locale,
        "isPartOf": site,
        "author": author,
    }
    if page_type != "WebSite":
        page["dateModified"] = note_last_modified(note)
        page["keywords"] = page_keywords(note)
    breadcrumb = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": name, "item": url}
            for i, (name, url) in enumerate(breadcrumb_items(note))
        ],
    }
    return json.dumps([page, breadcrumb], ensure_ascii=False, separators=(",", ":"))


def seo_head(note: Note, root_href: str) -> str:
    title = page_title(note)
    description = note_description(note)
    canonical = canonical_url(note)
    kind = "article" if page_kind(note) in {"concept", "playbook", "registry", "phase", "entry"} else "website"
    og_image = absolute_site_url("assets/og-image.png")
    lines = [
        f"<title>{html.escape(title)}</title>",
        f'<meta name="description" content="{html.escape(description)}">',
        f'<meta name="author" content="{html.escape(SITE_AUTHOR)}">',
        f'<meta name="application-name" content="{html.escape(SITE_SHORT_NAME)}">',
        f'<meta name="keywords" content="{html.escape(", ".join(page_keywords(note)))}">',
        f'<meta name="theme-color" content="{THEME_COLOR}">',
        '<meta name="color-scheme" content="light dark">',
        '<meta name="referrer" content="strict-origin-when-cross-origin">',
        ('<meta name="robots" content="noindex, follow">' if note.is_fallback else '<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large, max-video-preview:-1">'),
        f'<link rel="canonical" href="{html.escape(canonical)}">',
        f'<link rel="icon" href="{html.escape(root_asset(root_href, "favicon.svg"))}" type="image/svg+xml">',
        f'<link rel="icon" sizes="192x192" href="{html.escape(root_asset(root_href, "assets/icon-192.png"))}" type="image/png">',
        f'<link rel="apple-touch-icon" href="{html.escape(root_asset(root_href, "apple-touch-icon.png"))}">',
        f'<link rel="manifest" href="{html.escape(root_asset(root_href, "site.webmanifest"))}">',
        f'<meta property="og:site_name" content="{html.escape(SITE_NAME)}">',
        f'<meta property="og:locale" content="{OG_LOCALE.get(note.content_locale, "en_US")}">',
        *[f'<meta property="og:locale:alternate" content="{OG_LOCALE[loc]}">' for loc in LOCALES if loc != note.content_locale and has_real_translation(note, loc)],
        f'<meta property="og:type" content="{kind}">',
        f'<meta property="og:title" content="{html.escape(title)}">',
        f'<meta property="og:description" content="{html.escape(description)}">',
        f'<meta property="og:url" content="{html.escape(canonical)}">',
        f'<meta property="og:image" content="{html.escape(og_image)}">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{html.escape(SITE_NAME)}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{html.escape(title)}">',
        f'<meta name="twitter:description" content="{html.escape(description)}">',
        f'<meta name="twitter:image" content="{html.escape(og_image)}">',
        f'<script type="application/ld+json">{json_ld_for(note).replace("</", "<\\/")}</script>',
    ]
    for loc in LOCALES:
        if has_real_translation(note, loc):
            lines.append(f'<link rel="alternate" hreflang="{loc}" href="{html.escape(locale_url(note, loc))}">')
    x_default = f"{SITE_URL}/" if note.section == "" else locale_url(note, DEFAULT_LOCALE)
    lines.append(f'<link rel="alternate" hreflang="x-default" href="{html.escape(x_default)}">')
    return "\n".join(lines)


PAGE_TEMPLATE = """<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{seo_head}
<script>(function(){{try{{var t=localStorage.getItem('theme');if(!t)t=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';document.documentElement.setAttribute('data-theme',t);}}catch(e){{}}}})();</script>
<link rel="stylesheet" href="{css_href}?v={asset_ver}">
{math_head}
</head>
<body id="top" data-root="{root_href}" data-locale-root="{locale_root}" data-locale="{ui_locale}" data-content-locale="{content_locale}">
<a class="skip-link" href="#main">{skip_to_content}</a>
<div class="app {layout_class}">
{sidebar}
<div class="main-col">
<header class="topbar">
  <button id="sidebar-toggle" class="icon-btn menu-toggle" title="{nav_toggle}" aria-label="{nav_toggle}" aria-controls="primary-sidebar" aria-expanded="false">{menu_icon}</button>
  <div class="topbar-search search-shell">
    {search_icon}
    <input id="search" type="search" placeholder="{search_placeholder}" autocomplete="off" aria-label="{search_placeholder}" aria-controls="search-results" aria-expanded="false" aria-autocomplete="list">
    <kbd>⌘K</kbd>
  </div>
  <div class="topbar-actions">
    {lang_switcher}
    <a class="github-link" href="{github_url}" target="_blank" rel="noopener" aria-label="GitHub">{github_icon}<span class="gh-label">GitHub</span></a>
  </div>
</header>
<div id="search-results" role="listbox" aria-live="polite" hidden></div>
<div class="main-row">
<main class="content" id="main" tabindex="-1">
{breadcrumbs}
<header class="page-hero">
{page_meta}
</header>
<article class="{article_class}">
{body}
</article>
</main>
{toc}
</div>
</div>
</div>
<script src="{search_js_href}?v={asset_ver}"></script>
{math_scripts}
</body>
</html>
"""


def render_lang_switcher(note: Note, here: Path) -> str:
    links = []
    for loc in LOCALES:
        target = OUT / loc / note.rel_path.with_suffix(".html")
        href = os.path.relpath(target, here)
        active = loc == CURRENT_LOCALE
        links.append(
            f'<a class="lang-link{" active" if active else ""}" hreflang="{loc}" href="{html.escape(href)}" '
            f'aria-current="{"page" if active else "false"}">{html.escape(LOCALE_LABEL[loc])}</a>'
        )
    return f'<div class="lang-switch" role="group" aria-label="{html.escape(t("lang_switch_aria"))}">{"".join(links)}</div>'


def render_page(note: Note, body: str, sidebar: str, tree: dict[str, dict[str, list[Note]]], all_notes: list[Note]) -> str:
    here = note.out_path.parent
    root_href = os.path.relpath(OUT, here) or "."
    locale_root = os.path.relpath(loc_root(), here) or "."
    css_href = os.path.relpath(OUT / "assets" / "atlas.css", here)
    search_js_href = os.path.relpath(OUT / "assets" / "search.js", here)
    is_home = note.section == "" and note.rel_path == Path("index.md")
    toc = "" if is_home else render_toc(body)
    if not is_home:
        body += branch_nav_html(note, all_notes)
        body += related_notes_html(note, all_notes)
    # KaTeX is vendored locally and loaded only by pages that actually contain
    # mathematics, so a page without math costs nothing extra.
    math_head = ""
    math_scripts = ""
    if 'data-tex="' in body:
        katex_css = os.path.relpath(OUT / "assets" / "katex" / "katex.min.css", here)
        katex_js = os.path.relpath(OUT / "assets" / "katex" / "katex.min.js", here)
        math_js = os.path.relpath(OUT / "assets" / "math.js", here)
        math_head = f'<link rel="stylesheet" href="{html.escape(katex_css)}?v={ASSET_VER}">'
        math_scripts = (
            f'<script defer src="{html.escape(katex_js)}?v={ASSET_VER}"></script>'
            f'<script defer src="{html.escape(math_js)}?v={ASSET_VER}"></script>'
        )
    return PAGE_TEMPLATE.format(
        lang=note.content_locale,
        seo_head=seo_head(note, root_href),
        css_href=html.escape(css_href),
        asset_ver=ASSET_VER,
        root_href=html.escape(root_href),
        locale_root=html.escape(locale_root),
        ui_locale=html.escape(CURRENT_LOCALE),
        content_locale=html.escape(note.content_locale),
        layout_class="with-toc" if toc else "no-toc",
        sidebar=sidebar,
        nav_toggle=html.escape(t("nav_toggle")),
        skip_to_content=html.escape(t("skip_to_content")),
        menu_icon=icon_svg("menu"),
        search_icon=icon_svg("search", "search-ico"),
        search_placeholder=html.escape(t("search_placeholder")),
        lang_switcher=render_lang_switcher(note, here),
        github_url=html.escape(GITHUB_URL),
        github_icon=icon_svg("github"),
        breadcrumbs="" if is_home else breadcrumb_html(note),
        page_meta="" if is_home else page_meta_html(note),
        article_class="article-home" if is_home else "article-note",
        body=body,
        toc=toc,
        search_js_href=html.escape(search_js_href),
        math_head=math_head,
        math_scripts=math_scripts,
    )


def branch_nav_html(note: Note, all_notes: list[Note]) -> str:
    if page_kind(note) not in {"concept", "playbook"}:
        return ""
    slug = branch_slug(note)
    if not slug:
        return ""
    siblings = sorted(
        [n for n in all_notes if branch_slug(n) == slug and page_kind(n) in {"concept", "playbook"}],
        key=lambda n: (int(n.frontmatter.get("order", 99)) if str(n.frontmatter.get("order", "")).isdigit() else 99, n.title.lower()),
    )
    try:
        idx = next(i for i, n in enumerate(siblings) if n.rel_path == note.rel_path)
    except StopIteration:
        return ""
    here = note.out_path.parent
    parts = ['<nav class="branch-nav" aria-label="Within this branch">']
    prev_note = siblings[idx - 1] if idx > 0 else None
    next_note = siblings[idx + 1] if idx + 1 < len(siblings) else None
    if prev_note:
        href = os.path.relpath(loc_root() / prev_note.rel_path.with_suffix(".html"), here)
        parts.append(f'<a class="branch-nav-link" href="{html.escape(href)}"><span>{html.escape(t("previous"))}</span><strong>{html.escape(display_title(prev_note))}</strong></a>')
    else:
        parts.append('<span></span>')
    if next_note:
        href = os.path.relpath(loc_root() / next_note.rel_path.with_suffix(".html"), here)
        parts.append(f'<a class="branch-nav-link next" href="{html.escape(href)}"><span>{html.escape(t("next"))}</span><strong>{html.escape(display_title(next_note))}</strong></a>')
    parts.append("</nav>")
    return "\n" + "".join(parts)


def related_notes_html(note: Note, all_notes: list[Note]) -> str:
    if page_kind(note) not in {"concept", "playbook", "phase", "entry"}:
        return ""
    note_tags = {tag.lower() for tag in note.tags}
    slug = branch_slug(note)
    scored = []
    for other in all_notes:
        if other.rel_path == note.rel_path or page_kind(other) in {"index", "registry"}:
            continue
        score = 0
        if slug and branch_slug(other) == slug:
            score += 5
        score += len(note_tags.intersection({tag.lower() for tag in other.tags})) * 3
        if score:
            scored.append((score, other.title.lower(), other))
    if not scored:
        return ""
    here = note.out_path.parent
    cards = []
    for _, _, other in sorted(scored, key=lambda item: (-item[0], item[1]))[:4]:
        href = os.path.relpath(loc_root() / other.rel_path.with_suffix(".html"), here)
        label = branch_label(branch_slug(other)) if branch_slug(other) else t("bc_ai")
        cards.append(
            f'<a class="related-card" href="{html.escape(href)}"><span>{html.escape(label)}</span>'
            f'<strong>{html.escape(display_title(other))}</strong><small>{html.escape(display_description(other))}</small></a>'
        )
    return f'\n<section class="related-notes"><h2>{html.escape(t("related_notes"))}</h2><div class="related-grid">{"".join(cards)}</div></section>'


def root_by_slug_for_branch(tree: dict[str, dict[str, list[Note]]], slug: str) -> Note | None:
    notes_for_branch = branch_notes(tree, slug)
    return next((n for n in notes_for_branch if n.slug == "index"), None)


def _hero_geometry() -> dict[str, float | tuple]:
    """Everything the hero drawing prints is computed here from HERO_MATRIX.

    Nothing in the readout is typed by hand. If the matrix changes, the grid,
    the parallelogram, the eigen-lines, the singular-value bars and every
    printed figure change with it.
    """
    (a, b), (c, d) = HERO_MATRIX
    det = a * d - b * c
    trace = a + d
    disc = trace * trace - 4 * det
    if disc < 0:
        raise ValueError("HERO_MATRIX must have real eigenvalues for this drawing")
    root = math.sqrt(disc)
    lam1, lam2 = (trace + root) / 2, (trace - root) / 2

    def eigenvector(lam: float) -> tuple[float, float]:
        if abs(b) > 1e-12:
            v = (b, lam - a)
        elif abs(c) > 1e-12:
            v = (lam - d, c)
        else:
            v = (1.0, 0.0) if abs(lam - a) < abs(lam - d) else (0.0, 1.0)
        norm = math.hypot(*v)
        return (v[0] / norm, v[1] / norm)

    # Singular values from the eigenvalues of A^T A. The drawing uses the
    # 2x2 closed form; Spectra will not, and the atlas says why.
    p = a * a + c * c
    q = a * b + c * d
    r = b * b + d * d
    tr2, det2 = p + r, p * r - q * q
    gap = math.sqrt(max(tr2 * tr2 - 4 * det2, 0.0))
    s1 = math.sqrt((tr2 + gap) / 2)
    s2 = math.sqrt(max((tr2 - gap) / 2, 0.0))

    def unit(v: tuple[float, float]) -> tuple[float, float]:
        n = math.hypot(*v)
        return (v[0] / n, v[1] / n)

    v1 = unit((q, (tr2 + gap) / 2 - p)) if abs(q) > 1e-12 else (1.0, 0.0)
    v2 = (-v1[1], v1[0])

    def apply(v: tuple[float, float]) -> tuple[float, float]:
        return (a * v[0] + b * v[1], c * v[0] + d * v[1])

    u1 = tuple(x / s1 for x in apply(v1))
    u2 = tuple(x / s2 for x in apply(v2))
    # Reconstruct A = U S V^T in float64 and measure the residual we actually get.
    recon = [
        [u1[0] * s1 * v1[0] + u2[0] * s2 * v2[0], u1[0] * s1 * v1[1] + u2[0] * s2 * v2[1]],
        [u1[1] * s1 * v1[0] + u2[1] * s2 * v2[0], u1[1] * s1 * v1[1] + u2[1] * s2 * v2[1]],
    ]
    residual = math.sqrt(
        (recon[0][0] - a) ** 2 + (recon[0][1] - b) ** 2
        + (recon[1][0] - c) ** 2 + (recon[1][1] - d) ** 2
    )
    eps = sys.float_info.epsilon
    return {
        "a": a, "b": b, "c": c, "d": d,
        "det": det, "lam1": lam1, "lam2": lam2,
        "ev1": eigenvector(lam1), "ev2": eigenvector(lam2),
        "s1": s1, "s2": s2, "cond": s1 / s2 if s2 else float("inf"),
        "residual": residual, "tolerance": 8 * eps * s1, "eps": eps,
    }


def build_hero_drawing() -> str:
    """basis-transformation-spectrum-map — the hero technical drawing."""
    g = _hero_geometry()
    a, b, c, d = g["a"], g["b"], g["c"], g["d"]
    ox, oy, u = 104.0, 250.0, 44.0
    is_es = CURRENT_LOCALE == "es"

    def px(mx: float, my: float) -> tuple[float, float]:
        return (ox + u * mx, oy - u * my)

    def pt(mx: float, my: float) -> str:
        x, y = px(mx, my)
        return f"{x:.1f},{y:.1f}"

    def apply(v: tuple[float, float]) -> tuple[float, float]:
        return (a * v[0] + b * v[1], c * v[0] + d * v[1])

    parts: list[str] = []
    xmin, xmax, ymin, ymax = -1.3, 5.6, -2.2, 3.4

    # --- reference grid -----------------------------------------------------
    grid: list[str] = []
    k = math.ceil(xmin)
    while k <= xmax:
        grid.append(f'<line x1="{px(k, ymin)[0]:.1f}" y1="{px(k, ymin)[1]:.1f}" x2="{px(k, ymax)[0]:.1f}" y2="{px(k, ymax)[1]:.1f}"/>')
        k += 1
    k = math.ceil(ymin)
    while k <= ymax:
        grid.append(f'<line x1="{px(xmin, k)[0]:.1f}" y1="{px(xmin, k)[1]:.1f}" x2="{px(xmax, k)[0]:.1f}" y2="{px(xmax, k)[1]:.1f}"/>')
        k += 1
    parts.append(f'<g class="hd-grid">{"".join(grid)}</g>')

    # --- transformed grid: the image of every integer line under A ----------
    timg: list[str] = []
    for k in range(math.ceil(xmin), math.floor(xmax) + 1):
        p0, p1 = apply((k, ymin)), apply((k, ymax))
        timg.append(f'<line x1="{px(*p0)[0]:.1f}" y1="{px(*p0)[1]:.1f}" x2="{px(*p1)[0]:.1f}" y2="{px(*p1)[1]:.1f}"/>')
    for k in range(math.ceil(ymin), math.floor(ymax) + 1):
        p0, p1 = apply((xmin, k)), apply((xmax, k))
        timg.append(f'<line x1="{px(*p0)[0]:.1f}" y1="{px(*p0)[1]:.1f}" x2="{px(*p1)[0]:.1f}" y2="{px(*p1)[1]:.1f}"/>')
    parts.append(f'<g class="hd-grid-t" clip-path="url(#hd-clip)">{"".join(timg)}</g>')

    # --- axes ---------------------------------------------------------------
    parts.append(
        f'<g class="hd-axis"><line x1="{px(xmin, 0)[0]:.1f}" y1="{px(xmin, 0)[1]:.1f}" x2="{px(xmax, 0)[0]:.1f}" y2="{px(xmax, 0)[1]:.1f}"/>'
        f'<line x1="{px(0, ymin)[0]:.1f}" y1="{px(0, ymin)[1]:.1f}" x2="{px(0, ymax)[0]:.1f}" y2="{px(0, ymax)[1]:.1f}"/></g>'
    )

    # --- unit square and its image -----------------------------------------
    unit_square = " ".join(pt(*p) for p in ((0, 0), (1, 0), (1, 1), (0, 1)))
    img_square = " ".join(pt(*apply(p)) for p in ((0, 0), (1, 0), (1, 1), (0, 1)))
    parts.append(f'<polygon class="hd-unit" points="{unit_square}"/>')
    parts.append(f'<polygon class="hd-area" points="{img_square}"/>')
    cx, cy = px((0 + a + (a + b) + b) / 4, (0 + c + (c + d) + d) / 4)
    parts.append(f'<text class="hd-area-label" x="{cx:.1f}" y="{cy:.1f}" text-anchor="middle">det = {g["det"]:.2f}</text>')

    # --- invariant lines (one per eigenvector) ------------------------------
    for index, (vec, lam) in enumerate(((g["ev1"], g["lam1"]), (g["ev2"], g["lam2"]))):
        reach = 2.6
        x1, y1 = px(-vec[0] * reach, -vec[1] * reach)
        x2, y2 = px(vec[0] * reach, vec[1] * reach)
        parts.append(f'<line class="hd-invariant-line" x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
        # Label at the far end of the line, nudged clear of the axis it may sit on.
        reach_label = 4.5 if abs(vec[1]) < 1e-9 else 2.15
        tipx, tipy = px(vec[0] * reach_label, vec[1] * reach_label)
        parts.append(
            f'<text class="hd-invariant-label" x="{tipx + 10:.1f}" y="{tipy + (16 if abs(vec[1]) < 1e-9 else -8):.1f}" '
            f'text-anchor="start">&#955;{"&#8321;" if index == 0 else "&#8322;"} = {lam:.2f}</text>'
        )

    # The eigenvector that is not axis-aligned gets an explicit fixed marker.
    fixed = g["ev2"]
    fx, fy = apply((fixed[0], fixed[1]))
    parts.append(f'<circle class="hd-fixed" cx="{px(*fixed)[0]:.1f}" cy="{px(*fixed)[1]:.1f}" r="4.5"/>')
    parts.append(f'<circle class="hd-fixed-image" cx="{px(fx, fy)[0]:.1f}" cy="{px(fx, fy)[1]:.1f}" r="8"/>')

    # --- basis vectors before and after -------------------------------------
    def arrow(v: tuple[float, float], cls: str, label: str, dx: float = 8, dy: float = -8) -> str:
        x, y = px(*v)
        head = f'<line class="{cls}" x1="{ox:.1f}" y1="{oy:.1f}" x2="{x:.1f}" y2="{y:.1f}" marker-end="url(#hd-head-{cls.split("-")[-1]})"/>'
        text = f'<text class="hd-vec-label {cls}-label" x="{x + dx:.1f}" y="{y + dy:.1f}">{label}</text>'
        return head + text

    # Labels for anything sitting on the x-axis go below it, so the area
    # parallelogram above the axis stays legible.
    parts.append(arrow(apply((1, 0)), "hd-vec-transform", "Ae&#8321;", -14, 17))
    parts.append(arrow(apply((0, 1)), "hd-vec-transform", "Ae&#8322;", 10, -8))
    parts.append(arrow((1, 0), "hd-vec-basis", "e&#8321;", -4, 17))
    parts.append(arrow((0, 1), "hd-vec-basis", "e&#8322;", -28, -4))

    # e2 leaves its own line; that contrast is the point of the drawing.
    parts.append(
        f'<path class="hd-departure" d="M {px(0, 1)[0]:.1f} {px(0, 1)[1]:.1f} '
        f'Q {px(1.0, 1.35)[0]:.1f} {px(1.0, 1.35)[1]:.1f} {px(*apply((0, 1)))[0]:.1f} {px(*apply((0, 1)))[1]:.1f}"/>'
    )
    qx, qy = px(1.15, 1.72)
    parts.append(f'<text class="hd-note" x="{qx:.1f}" y="{qy:.1f}" text-anchor="middle">{"sale de su recta" if is_es else "leaves its line"}</text>')

    # --- orthogonal projection of Ae2 onto the invariant line ---------------
    w = apply((0, 1))
    dirv = g["ev2"]
    coeff = w[0] * dirv[0] + w[1] * dirv[1]
    proj = (coeff * dirv[0], coeff * dirv[1])
    parts.append(f'<line class="hd-proj-drop" x1="{px(*w)[0]:.1f}" y1="{px(*w)[1]:.1f}" x2="{px(*proj)[0]:.1f}" y2="{px(*proj)[1]:.1f}"/>')
    parts.append(f'<line class="hd-proj" x1="{ox:.1f}" y1="{oy:.1f}" x2="{px(*proj)[0]:.1f}" y2="{px(*proj)[1]:.1f}"/>')
    # Right-angle mark built from the two unit directions at the foot.
    perp = (w[0] - proj[0], w[1] - proj[1])
    pn = math.hypot(*perp)
    perp = (perp[0] / pn, perp[1] / pn)
    m = 0.30
    corner = [
        px(proj[0] + dirv[0] * m, proj[1] + dirv[1] * m),
        px(proj[0] + (dirv[0] + perp[0]) * m, proj[1] + (dirv[1] + perp[1]) * m),
        px(proj[0] + perp[0] * m, proj[1] + perp[1] * m),
    ]
    parts.append('<polyline class="hd-right-angle" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in corner) + '"/>')
    parts.append(f'<circle class="hd-foot" cx="{px(*proj)[0]:.1f}" cy="{px(*proj)[1]:.1f}" r="3"/>')

    # --- singular value bars -------------------------------------------------
    bars: list[str] = []
    bar_x, bar_top, bar_w = 430.0, 166.0, 178.0
    scale = bar_w / g["s1"]
    for index, sigma in enumerate((g["s1"], g["s2"])):
        y = bar_top + index * 26
        bars.append(f'<rect class="hd-bar-track" x="{bar_x}" y="{y}" width="{bar_w:.1f}" height="12" rx="2"/>')
        bars.append(f'<rect class="hd-bar hd-bar-{index + 1}" x="{bar_x}" y="{y}" width="{sigma * scale:.1f}" height="12" rx="2"/>')
        bars.append(f'<text class="hd-bar-label" x="{bar_x - 10}" y="{y + 10.5}" text-anchor="end">&#963;{"&#8321;" if index == 0 else "&#8322;"}</text>')
        bars.append(f'<text class="hd-bar-value" x="{bar_x + bar_w + 8:.1f}" y="{y + 10.5}">{sigma:.2f}</text>')
    parts.append(f'<g class="hd-bars">{"".join(bars)}</g>')

    # --- readout -------------------------------------------------------------
    readout = [
        ("A", f"[{a:.0f} {b:.0f} ; {c:.0f} {d:.0f}]"),
        ("det(A)", f"{g['det']:.2f}"),
        ("&#955;&#8321;, &#955;&#8322;", f"{g['lam1']:.2f}, {g['lam2']:.2f}"),
        ("&#963;&#8321;, &#963;&#8322;", f"{g['s1']:.2f}, {g['s2']:.2f}"),
        ("cond&#8322;(A)", f"{g['cond']:.2f}"),
        ("&#8214;A &#8722; U&#931;V&#7488;&#8214;", f"{g['residual']:.1e}"),
        ("tol = 8&#949;&#963;&#8321;", f"{g['tolerance']:.1e}"),
    ]
    rows: list[str] = []
    for index, (key, value) in enumerate(readout):
        y = 236 + index * 19
        cls = " hd-row-num" if index >= 5 else ""
        rows.append(f'<text class="hd-key{cls}" x="430" y="{y}">{key}</text>')
        rows.append(f'<text class="hd-val{cls}" x="686" y="{y}" text-anchor="end">{value}</text>')
    parts.append(f'<g class="hd-readout">{"".join(rows)}</g>')

    stages = (
        ("UNIT GRID", "GRILLA"),
        ("BASIS", "BASE"),
        ("MAP A", "MAPA A"),
        ("VOLUME", "VOLUMEN"),
        ("INVARIANTS", "INVAR."),
        ("SPECTRUM", "ESPECTRO"),
        ("TOLERANCE", "TOLERANCIA"),
    )
    chain: list[str] = []
    for index, pair in enumerate(stages):
        chain.append(f'<text class="hd-stage" x="{40 + index * 96}" y="26">{pair[1] if is_es else pair[0]}</text>')
        if index < len(stages) - 1:
            chain.append(f'<line class="hd-stage-link" x1="{40 + index * 96 + 62}" y1="22" x2="{40 + (index + 1) * 96 - 6}" y2="22"/>')
    parts.append(f'<g class="hd-chain">{"".join(chain)}</g>')
    parts.append(f'<text class="hd-caption" x="430" y="148">{"VALORES SINGULARES" if is_es else "SINGULAR VALUES"}</text>')
    parts.append(f'<text class="hd-caption" x="40" y="52">{"GRILLA ORIGINAL Y GRILLA TRANSFORMADA" if is_es else "ORIGINAL GRID AND TRANSFORMED GRID"}</text>')

    title = "basis-transformation-spectrum-map"
    desc = (
        "Una grilla unitaria con sus vectores base e1 y e2 es transformada por la matriz A = [3 2; 0 1]. "
        "El cuadrado unitario se convierte en un paralelogramo de área 3, que es el determinante. "
        "Dos rectas invariantes atraviesan el origen: sobre una, los vectores se escalan por lambda uno igual a 3; "
        "sobre la otra se quedan fijos con lambda dos igual a 1. La imagen de e2 se sale de su recta original, "
        "y su proyección ortogonal sobre la recta invariante se marca con un ángulo recto. "
        "Las barras muestran los valores singulares 3.65 y 0.82, con número de condición 4.44. "
        "La lectura numérica cierra con el residuo de la reconstrucción en punto flotante, 4.4e-16."
        if is_es else
        "A unit grid with its basis vectors e1 and e2 is transformed by the matrix A = [3 2; 0 1]. "
        "The unit square becomes a parallelogram of area 3, which is the determinant. "
        "Two invariant lines pass through the origin: on one, vectors are scaled by lambda one equal to 3; "
        "on the other they stay fixed with lambda two equal to 1. The image of e2 leaves its original line, "
        "and its orthogonal projection onto the invariant line is marked with a right angle. "
        "The bars show the singular values 3.65 and 0.82, with condition number 4.44. "
        "The numeric readout closes with the floating-point reconstruction residual, 4.4e-16."
    )
    defs = (
        '<defs>'
        f'<clipPath id="hd-clip"><rect x="34" y="62" width="372" height="304"/></clipPath>'
        '<marker id="hd-head-basis" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
        '<path d="M0 0 L10 5 L0 10 z" class="hd-head-basis"/></marker>'
        '<marker id="hd-head-transform" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">'
        '<path d="M0 0 L10 5 L0 10 z" class="hd-head-transform"/></marker>'
        '</defs>'
    )
    return (
        '<svg class="hero-drawing" id="basis-transformation-spectrum-map" viewBox="0 0 720 380" '
        f'role="img" aria-labelledby="hd-title hd-desc" preserveAspectRatio="xMidYMid meet">'
        f'<title id="hd-title">{html.escape(title)}</title><desc id="hd-desc">{html.escape(desc)}</desc>'
        f'{defs}{"".join(parts)}</svg>'
    )


def build_home(tree: dict[str, dict[str, list[Note]]], notes: list[Note]) -> str:
    section_root = [n for n in notes if n.section == SECTION and len(n.rel_path.parts) == 2]
    root_by_slug = {n.slug: n for n in section_root}
    registry_notes = [n for n in section_root if n.slug.endswith("-registry") or n.slug == "spectra-roadmap"]
    atomic_count = sum(1 for n in notes if len(n.rel_path.parts) == 3 and n.rel_path.name != "index.md")
    is_es = CURRENT_LOCALE == "es"
    lines: list[str] = []

    # --- hero ----------------------------------------------------------------
    lines.append('<section class="atlas-hero math-hero">')
    lines.append('<div class="hero-copy">')
    lines.append('<div class="hero-crumb"><span>spectra</span><span>/</span><span>basis B</span><span>/</span><span>tol 8&#949;&#963;&#8321;</span></div>')
    lines.append(f'<span class="hero-kicker">{html.escape(t("home_badge"))}</span>')
    lines.append(f'<h1>{html.escape(t("home_title"))}</h1>')
    lines.append(f'<p class="hero-subtitle">{html.escape(t("home_subtitle"))}</p>')
    lines.append(f'<p class="hero-tagline">{html.escape(t("home_tagline"))}</p>')
    lines.append(f'<p class="hero-lede">{html.escape(t("home_lede"))}</p>')
    lines.append('<div class="hero-actions">')
    lines.append(f'<a class="btn btn-primary" href="{SECTION}/start-here.html">{icon_svg("compass")}{html.escape(t("home_explore"))}</a>')
    lines.append(f'<a class="btn btn-ghost" href="{SECTION}/spectra-roadmap.html">{icon_svg("workflow")}{html.escape(t("home_playbooks"))}</a>')
    lines.append('</div></div>')
    lines.append(f'<figure class="hero-figure" aria-label="{html.escape(t("scheme_aria"))}">{build_hero_drawing()}</figure>')
    lines.append('</section>')

    stats = [
        (len(notes), t("stat_pages"), "file"),
        (len(BRANCHES), t("stat_branches"), "nodes"),
        (len(SPINE_ROADMAP), t("stat_milestones"), "workflow"),
        (atomic_count, t("stat_atomic"), "proof"),
    ]
    lines.append('<section class="hero-stats stats-strip">')
    for value, label, icon in stats:
        lines.append(f'<div class="hero-stat">{icon_svg(icon)}<div><strong>{value}</strong><span>{html.escape(label)}</span></div></div>')
    lines.append('</section>')

    # --- core correction: a matrix is not a table of numbers ------------------
    lines.append(
        f'<section class="thesis-panel"><span class="section-eyebrow">{html.escape(t("thesis_eyebrow"))}</span>'
        f'<h2>{html.escape(t("thesis_h2"))}</h2><p>{html.escape(t("thesis_p"))}</p>'
        '<div class="representation-grid">'
        f'<article class="rep-card"><b>{"OBJETO" if is_es else "OBJECT"}</b><span>T : V &#8594; W</span>'
        f'<small>{"Existe sin coordenadas." if is_es else "Exists without coordinates."}</small></article>'
        f'<article class="rep-card rep-basis"><b>{"BASE ELEGIDA" if is_es else "CHOSEN BASIS"}</b><span>B = (b&#8321;, &#8230;, b&#8345;)</span>'
        f'<small>{"Una decisión, no un hecho." if is_es else "A decision, not a fact."}</small></article>'
        f'<article class="rep-card rep-matrix"><b>{"REPRESENTACIÓN" if is_es else "REPRESENTATION"}</b><span>[T]<sub>B</sub></span>'
        f'<small>{"La matriz. Sin B no significa nada." if is_es else "The matrix. Without B it means nothing."}</small></article>'
        f'<article class="rep-card rep-invariant"><b>{"INVARIANTE" if is_es else "INVARIANT"}</b><span>det, tr, rank, &#955;</span>'
        f'<small>{"Sobrevive al cambio de base." if is_es else "Survives the change of basis."}</small></article>'
        '</div></section>'
    )

    # --- method --------------------------------------------------------------
    lines.append(
        f'<section class="cycle-section"><span class="section-eyebrow">{html.escape(t("cycle_eyebrow"))}</span>'
        f'<h2>{html.escape(t("cycle_h2"))}</h2><p>{html.escape(t("cycle_p"))}</p><div class="cycle-grid">'
        f'<article class="cycle-card cycle-prove"><span class="tech-badge badge-proved">01</span><h3>{html.escape(t("cycle_prove"))}</h3><p>{html.escape(t("cycle_prove_copy"))}</p></article>'
        f'<article class="cycle-card cycle-build"><span class="tech-badge badge-computation">02</span><h3>{html.escape(t("cycle_build"))}</h3><p>{html.escape(t("cycle_build_copy"))}</p></article>'
        f'<article class="cycle-card cycle-break"><span class="tech-badge badge-unstable">03</span><h3>{html.escape(t("cycle_break"))}</h3><p>{html.escape(t("cycle_break_copy"))}</p></article>'
        '</div></section>'
    )

    # --- exact versus numerical ----------------------------------------------
    lines.append(
        f'<section class="exact-panel"><div><span class="section-eyebrow">{html.escape(t("exact_eyebrow"))}</span>'
        f'<h2>{html.escape(t("exact_h2"))}</h2><p>{html.escape(t("exact_p"))}</p></div>'
        '<div class="exact-columns">'
        f'<article class="exact-card exact-exact"><b>{html.escape(t("exact_left"))}</b>'
        '<code>Q&#7488;Q = I</code><code>det(AB) = det(A)det(B)</code><code>rank + nullity = n</code>'
        f'<small>{"Verdadero para todo input, sin excepción." if is_es else "True for every input, without exception."}</small></article>'
        f'<article class="exact-card exact-float"><b>{html.escape(t("exact_right"))}</b>'
        '<code>&#8214;Q&#7488;Q &#8722; I&#8214; &#8804; tol</code><code>|det(AB) &#8722; det(A)det(B)| &#8804; tol</code><code>rank = #{&#963;&#7522; &gt; tol}</code>'
        f'<small>{"Cada línea declara norma, tolerancia y justificación." if is_es else "Every line declares a norm, a tolerance and a justification."}</small></article>'
        '</div></section>'
    )

    # --- learning paths ------------------------------------------------------
    lines.append('<section class="path-intro"><div>')
    lines.append(f'<span class="section-eyebrow">{html.escape(t("path_eyebrow"))}</span><h2>{html.escape(t("path_h2"))}</h2><p>{html.escape(t("path_p"))}</p>')
    lines.append(f'<div class="prereq-note"><strong>{html.escape(t("prereq_label"))}</strong><span>{html.escape(t("prereq_copy"))}</span></div></div>')
    lines.append(f'<a class="path-intro-cta" href="{SECTION}/start-here.html">{html.escape(t("path_cta"))}{icon_svg("arrow")}</a></section>')
    lines.append('<section class="learning-path-grid">')
    for title, route, branch in LEARNING_PATHS[CURRENT_LOCALE]:
        lines.append(f'<a class="learning-path-card" href="{SECTION}/{html.escape(branch)}/index.html"><span class="tech-badge node">PATH</span><h3>{html.escape(title)}</h3><p>{html.escape(route)}</p></a>')
    lines.append('</section>')

    # --- spine project -------------------------------------------------------
    spine_index = root_by_slug.get("spectra-roadmap")
    lines.append('<section class="spine-section" id="spectra"><div class="spine-head">')
    lines.append(f'<div><span class="section-eyebrow">{html.escape(t("spine_eyebrow"))}</span><h2>{html.escape(t("spine_h2"))}</h2><p>{html.escape(t("spine_p"))}</p></div>')
    if spine_index:
        lines.append(f'<a class="btn btn-ghost" href="{html.escape(spine_index.url)}">{html.escape(t("spine_cta"))}{icon_svg("arrow")}</a>')
    lines.append('</div><div class="roadmap-grid">')
    for step in SPINE_ROADMAP:
        copy = step[CURRENT_LOCALE]
        labels = " · ".join(branch_label(slug) for slug in step["branches"])
        lines.append(
            f'<article class="roadmap-card"><div class="roadmap-version">{html.escape(step["version"])}<span>{html.escape(t("roadmap_status"))}</span></div>'
            f'<div class="roadmap-icon">{icon_svg(str(step["icon"]))}</div><h3>{html.escape(str(copy["title"]))}</h3>'
            f'<dl><dt>{html.escape(t("roadmap_layer"))}</dt><dd>{html.escape(str(copy["modules"]))}</dd>'
            f'<dt>{html.escape(t("roadmap_theorems"))}</dt><dd>{html.escape(str(copy["theorems"]))}</dd>'
            f'<dt>{html.escape(t("roadmap_invariant"))}</dt><dd class="rd-invariant">{html.escape(str(copy["invariant"]))}</dd>'
            f'<dt>{html.escape(t("roadmap_failure"))}</dt><dd class="rd-failure">{html.escape(str(copy["failure"]))}</dd>'
            f'<dt>{html.escape(t("roadmap_branches"))}</dt><dd>{html.escape(labels)}</dd>'
            f'<dt>{html.escape(t("roadmap_output"))}</dt><dd>{html.escape(str(copy["artifact"]))}</dd></dl></article>'
        )
    lines.append('</div></section>')

    # --- concept map ---------------------------------------------------------
    chains = (
        ("vector space", "basis", "coordinates", "linear map", "matrix"),
        ("matrix", "elimination", "rank", "four subspaces", "determinant"),
        ("inner product", "orthogonality", "projection", "least squares", "QR"),
        ("change of basis", "eigenvalue", "spectral theorem", "SVD", "low-rank"),
        ("SVD", "high dimension", "cosine similarity", "embedding", "retrieval"),
        ("every object", "condition number", "stability", "tolerance", "verification"),
    ) if not is_es else (
        ("espacio vectorial", "base", "coordenadas", "transformación", "matriz"),
        ("matriz", "eliminación", "rango", "cuatro subespacios", "determinante"),
        ("producto interno", "ortogonalidad", "proyección", "mínimos cuadrados", "QR"),
        ("cambio de base", "autovalor", "teorema espectral", "SVD", "rango bajo"),
        ("SVD", "dimensión alta", "similaridad coseno", "embedding", "retrieval"),
        ("todo objeto", "número de condición", "estabilidad", "tolerancia", "verificación"),
    )
    lines.append(f'<section class="concept-map"><span class="section-eyebrow">{html.escape(t("concept_eyebrow"))}</span><h2>{html.escape(t("concept_h2"))}</h2><div class="concept-chains">')
    for chain in chains:
        cells = '<span class="cc-arrow" aria-hidden="true">&#8594;</span>'.join(f'<span class="cc-node">{html.escape(node)}</span>' for node in chain)
        lines.append(f'<div class="concept-chain">{cells}</div>')
    lines.append('</div></section>')

    # --- phases and branches --------------------------------------------------
    for phase in PHASES:
        group = str(phase["key"])
        branch_slugs = [slug for slug in BRANCHES if branch_group(slug) == group and branch_notes(tree, slug)]
        entry_cards = ORIENTATION_ENTRY_CARDS if group == "Orientation" else ()
        lines.append(
            f'<section class="phase-section" id="phase-{slugify(group)}"><header class="phase-section-head">'
            f'<div class="phs-num">{html.escape(str(phase["num"]))}</div><div>'
            f'<div class="phs-eyebrow">{html.escape(t("phase_label"))} {html.escape(str(phase["num"]))} &#183; {html.escape(t(f"tag_{group}"))}</div>'
            f'<h2>{html.escape(group_label(group))}</h2><p>{html.escape(t(f"intent_{group}"))}</p></div>'
            f'<a class="phase-jump" href="{html.escape(str(phase["href"]))}">{html.escape(t("phase_overview"))}{icon_svg("arrow")}</a>'
            '</header><div class="branch-grid">'
        )
        for slug, icon, accent in entry_cards:
            note = root_by_slug.get(slug)
            if note:
                lines.append(
                    f'<a class="branch-card entry-card accent-{accent}" href="{html.escape(note.url)}">'
                    f'<div class="bc-head"><span class="bc-icon">{icon_svg(icon)}</span></div>'
                    f'<h3>{html.escape(display_title(note))}</h3><p>{html.escape(display_description(note))}</p>'
                    f'<span class="bc-cta">{html.escape(t("branch_explore"))}{icon_svg("arrow")}</span></a>'
                )
        for slug in branch_slugs:
            meta = BRANCHES[slug]
            lines.append(
                f'<a class="branch-card accent-{html.escape(branch_accent(slug))}" href="{SECTION}/{slug}/index.html">'
                f'<div class="bc-head"><span class="bc-icon">{icon_svg(str(meta["icon"]))}</span>'
                f'<span class="bc-status">{html.escape(t("branch_status"))}</span></div>'
                f'<h3>{html.escape(branch_label(slug))}</h3><p>{html.escape(branch_summary(slug))}</p>'
                f'<span class="bc-meta">{meta["planned_notes"]} {html.escape(t("branch_notes_suffix"))}</span></a>'
            )
        lines.append('</div></section>')

    # --- result status legend --------------------------------------------------
    statuses = (
        ("proved", t("status_stable"), "Proved in this atlas" if not is_es else "Demostrado en este atlas",
         "The proof is written out, every hypothesis is named, and the strategy is explained." if not is_es else "La demostración está escrita, cada hipótesis está nombrada y la estrategia está explicada."),
        ("cited", t("status_conditional"), "Cited to a primary source" if not is_es else "Citado a una fuente primaria",
         "The statement is used with an exact reference: author, work, edition, and result number." if not is_es else "El enunciado se usa con referencia exacta: autor, obra, edición y número de resultado."),
        ("deferred", t("status_experimental"), "Deferred on purpose" if not is_es else "Diferido a propósito",
         "Too technical for the level at which it first appears. Said out loud, never disguised as proved." if not is_es else "Demasiado técnico para el nivel donde aparece primero. Se dice en voz alta, nunca se disfraza de demostrado."),
        ("measured", t("status_fallback"), "Measured, not asserted" if not is_es else "Medido, no afirmado",
         "A numerical claim with a seed, a norm, a tolerance and the observed error." if not is_es else "Una afirmación numérica con seed, norma, tolerancia y error observado."),
    )
    lines.append(
        f'<section class="stability-section"><span class="section-eyebrow">{html.escape(t("stability_eyebrow"))}</span>'
        f'<h2>{html.escape(t("stability_h2"))}</h2><p>{html.escape(t("stability_p"))}</p><div class="stability-grid">'
    )
    for status, label, title, desc in statuses:
        lines.append(f'<article class="stability-card status-{status}"><span>{html.escape(label)}</span><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p></article>')
    lines.append('</div></section>')

    # --- registries -------------------------------------------------------------
    if registry_notes:
        lines.append(
            f'<section class="reference-panel" id="registries"><span class="section-eyebrow">{html.escape(t("ref_eyebrow"))}</span>'
            f'<h2>{html.escape(t("ref_h2"))}</h2><p>{html.escape(t("ref_p"))}</p><div class="reference-list">'
        )
        for note in registry_notes:
            lines.append(f'<a href="{html.escape(note.url)}">{html.escape(display_title(note))}</a>')
        lines.append('</div></section>')

    # --- the series -------------------------------------------------------------
    series = (
        ("math-notes", "Linear Algebra" if not is_es else "Álgebra Lineal",
         "This atlas. Vector spaces, bases, linear maps, elimination, structure, orthogonality, spectra, the SVD, high-dimensional geometry, embeddings and numerical linear algebra." if not is_es else "Este atlas. Espacios vectoriales, bases, transformaciones lineales, eliminación, estructura, ortogonalidad, espectros, SVD, geometría en dimensión alta, embeddings y álgebra lineal numérica.", "current"),
        ("math-notes-ii", "Analysis, Calculus and Optimization" if not is_es else "Análisis, Cálculo y Optimización",
         "Limits, continuity, the derivative as the best linear approximation, integration, series, gradients, Jacobians, Hessians, convex optimization and numerical methods." if not is_es else "Límites, continuidad, la derivada como mejor aproximación lineal, integración, series, gradientes, jacobianos, hessianos, optimización convexa y métodos numéricos.", "planned"),
        ("math-notes-iii", "Probability, Statistics and Information" if not is_es else "Probabilidad, Estadística e Información",
         "Probability spaces, random variables, distributions, expectation, concentration, inference, entropy and information theory." if not is_es else "Espacios de probabilidad, variables aleatorias, distribuciones, esperanza, concentración, inferencia, entropía y teoría de la información.", "planned"),
        ("math-notes-iv", "Discrete Mathematics, Logic and Type Theory" if not is_es else "Matemática Discreta, Lógica y Teoría de Tipos",
         "Logic, set theory, combinatorics, graphs, applied category theory and Curry-Howard. Possible rather than committed." if not is_es else "Lógica, teoría de conjuntos, combinatoria, grafos, teoría de categorías aplicada y Curry-Howard. Posible, no comprometido.", "possible"),
    )
    lines.append(
        f'<section class="series-section"><span class="section-eyebrow">{html.escape(t("series_eyebrow"))}</span>'
        f'<h2>{html.escape(t("series_h2"))}</h2><p>{html.escape(t("series_p"))}</p><div class="series-grid">'
    )
    for repo, title, desc, state in series:
        lines.append(f'<article class="series-card series-{state}"><code>{html.escape(repo)}</code><h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p></article>')
    lines.append('</div></section>')

    # --- related atlases ---------------------------------------------------------
    lines.append(
        f'<section class="related-atlases"><span class="section-eyebrow">{html.escape(t("continuity_eyebrow"))}</span>'
        f'<h2>{html.escape(t("continuity_h2"))}</h2><p>{html.escape(t("continuity_p"))}</p><div class="related-atlas-grid">'
    )
    for atlas in RELATED_ATLASES:
        copy = atlas[CURRENT_LOCALE]
        localized_site = f'{atlas["site"].rstrip("/")}/{CURRENT_LOCALE}/index.html'
        lines.append(
            f'<article class="atlas-{html.escape(str(atlas["accent"]))}"><h3>{html.escape(str(copy["title"]))}</h3><p>{html.escape(str(copy["summary"]))}</p>'
            f'<div><a href="{html.escape(localized_site)}" target="_blank" rel="noopener">{html.escape(t("continuity_open"))}</a>'
            f'<a href="{html.escape(str(atlas["github"]))}" target="_blank" rel="noopener">{html.escape(t("continuity_repo"))}</a></div></article>'
        )
    lines.append('</div></section>')

    lines.append(
        f'<footer class="home-footer"><div><strong>{html.escape(SITE_NAME)} &#183; {html.escape(SITE_AUTHOR)}</strong>'
        f'<p>{html.escape(t("footer_about"))}</p></div><div class="footer-links">'
        f'<a href="{html.escape(GITHUB_URL)}" target="_blank" rel="noopener">GitHub</a>'
        f'<a href="{SECTION}/start-here.html">{html.escape(t("footer_start"))}</a>'
        f'<a href="{SECTION}/index.html">{html.escape(t("footer_index"))}</a></div></footer>'
    )
    return "\n".join(lines)


def count_label(count: int, singular_key: str, plural_key: str) -> str:
    return f"{count} {t(singular_key) if count == 1 else t(plural_key)}"


# --------------------------------------------------------------------------
# Mathematical typesetting
#
# This is the single architectural divergence from the sibling atlases. LaTeX
# written between $...$ and $$...$$ is lifted out of the Markdown before the
# renderer touches it, replaced by an inert alphanumeric token, and re-inserted
# afterwards as a wrapper element carrying:
#
#   data-tex        the source, for the client-side KaTeX pass
#   aria-label      a readable text alternative, so the block is not silence
#   <code>          the LaTeX source, visible whenever JavaScript is absent
#
# Nothing about the pipeline requires Node at build time and nothing is fetched
# from a CDN: KaTeX is vendored under static/assets/katex/.
# --------------------------------------------------------------------------

MATH_TOKEN = "xMATHx{}xENDx"
MATH_TOKEN_RE = re.compile(r"xMATHx(\d+)xENDx")
MATH_ALT_RE = re.compile(r"(?m)^[ \t]*<!--\s*math-alt:\s*(.+?)\s*-->[ \t]*$")
DISPLAY_MATH_RE = re.compile(r"\$\$(.+?)\$\$", re.DOTALL)
INLINE_MATH_RE = re.compile(r"(?<![\\$])\$(?!\s)((?:[^$\\\n]|\\.)+?)(?<!\s)\$(?!\$)")

GREEK_SPEECH = {
    "alpha": ("alpha", "alfa"), "beta": ("beta", "beta"), "gamma": ("gamma", "gamma"),
    "delta": ("delta", "delta"), "epsilon": ("epsilon", "épsilon"), "varepsilon": ("epsilon", "épsilon"),
    "zeta": ("zeta", "zeta"), "eta": ("eta", "eta"), "theta": ("theta", "theta"),
    "kappa": ("kappa", "kappa"), "lambda": ("lambda", "lambda"), "mu": ("mu", "mu"),
    "nu": ("nu", "nu"), "xi": ("xi", "xi"), "pi": ("pi", "pi"), "rho": ("rho", "rho"),
    "sigma": ("sigma", "sigma"), "tau": ("tau", "tau"), "phi": ("phi", "phi"),
    "varphi": ("phi", "phi"), "chi": ("chi", "ji"), "psi": ("psi", "psi"), "omega": ("omega", "omega"),
    "Gamma": ("capital gamma", "gamma mayúscula"), "Delta": ("capital delta", "delta mayúscula"),
    "Theta": ("capital theta", "theta mayúscula"), "Lambda": ("capital lambda", "lambda mayúscula"),
    "Sigma": ("capital sigma", "sigma mayúscula"), "Phi": ("capital phi", "phi mayúscula"),
    "Psi": ("capital psi", "psi mayúscula"), "Omega": ("capital omega", "omega mayúscula"),
}

SYMBOL_SPEECH = {
    r"\in": ("is in", "pertenece a"), r"\notin": ("is not in", "no pertenece a"),
    r"\subseteq": ("is a subset of", "es subconjunto de"), r"\subset": ("is a proper subset of", "es subconjunto propio de"),
    r"\forall": ("for every", "para todo"), r"\exists": ("there exists", "existe"),
    r"\nexists": ("there is no", "no existe"),
    r"\implies": ("implies", "implica"), r"\iff": ("if and only if", "si y solo si"),
    r"\Rightarrow": ("implies", "implica"), r"\Leftrightarrow": ("if and only if", "si y solo si"),
    r"\mapsto": ("maps to", "va a"), r"\to": ("to", "a"),
    r"\leq": ("is at most", "es a lo sumo"), r"\le": ("is at most", "es a lo sumo"),
    r"\geq": ("is at least", "es al menos"), r"\ge": ("is at least", "es al menos"),
    r"\neq": ("is not equal to", "no es igual a"), r"\ne": ("is not equal to", "no es igual a"),
    r"\approx": ("is approximately", "es aproximadamente"),
    r"\equiv": ("is equivalent to", "es equivalente a"),
    r"\perp": ("is orthogonal to", "es ortogonal a"),
    r"\times": ("times", "por"), r"\cdot": ("dot", "punto"),
    r"\otimes": ("tensor", "tensor"), r"\oplus": ("direct sum", "suma directa"),
    r"\cap": ("intersect", "intersección"), r"\cup": ("union", "unión"),
    r"\setminus": ("minus", "menos"), r"\emptyset": ("the empty set", "el conjunto vacío"),
    r"\infty": ("infinity", "infinito"),
    r"\sum": ("the sum of", "la suma de"), r"\prod": ("the product of", "el producto de"),
    r"\int": ("the integral of", "la integral de"),
    r"\lim": ("the limit of", "el límite de"),
    r"\min": ("min", "min"), r"\max": ("max", "max"),
    r"\dots": ("and so on", "y así siguiendo"), r"\ldots": ("and so on", "y así siguiendo"),
    r"\cdots": ("and so on", "y así siguiendo"), r"\vdots": ("and so on", "y así siguiendo"),
    r"\langle": ("the inner product of", "el producto interno de"), r"\rangle": ("", ""),
    r"\mathbb{R}": ("the reals", "los reales"), r"\mathbb{C}": ("the complex numbers", "los complejos"),
    r"\mathbb{Q}": ("the rationals", "los racionales"), r"\mathbb{Z}": ("the integers", "los enteros"),
    r"\mathbb{N}": ("the naturals", "los naturales"), r"\mathbb{F}": ("a field", "un campo"),
    r"\det": ("the determinant of", "el determinante de"),
    r"\dim": ("the dimension of", "la dimensión de"),
    r"\ker": ("the kernel of", "el núcleo de"),
    r"\operatorname{rank}": ("rank", "rango"),
    r"\operatorname{span}": ("the span of", "el span de"),
    r"\operatorname{tr}": ("trace", "traza"),
    r"\operatorname{cond}": ("the condition number of", "el número de condición de"),
    r"\|": ("norm", "norma"),
    r"\lVert": ("the norm of", "la norma de"), r"\rVert": ("", ""),
    r"\hat": ("hat", "sombrero"), r"\bar": ("bar", "barra"),
    r"\pm": ("plus or minus", "más o menos"),
    r"\sqrt": ("the square root of", "la raíz cuadrada de"),
    r"\top": ("transpose", "transpuesta"),
}


def math_speech(tex: str, locale: str) -> str:
    """Best-effort readable rendering of a LaTeX fragment.

    This is a text alternative, not a specification-grade MathML translation.
    Authors override it with an explicit `<!-- math-alt: ... -->` comment when
    the automatic reading is not good enough, and the atlas expects that
    override on any expression whose structure matters.
    """
    idx = 0 if locale == "en" else 1
    s = tex
    s = re.sub(r"\\begin\{[a-z]*matrix\}", " the matrix with rows ", s)
    s = re.sub(r"\\end\{[a-z]*matrix\}", " ", s)
    s = re.sub(r"\\begin\{[a-z]*\}|\\end\{[a-z]*\}", " ", s)
    s = s.replace("\\\\", " ; next row ")
    s = re.sub(r"\\frac\s*\{(.+?)\}\s*\{(.+?)\}", r" \1 over \2 " if idx == 0 else r" \1 sobre \2 ", s)
    s = re.sub(r"\^\s*\{?\\?top\}?|\^\s*\{?T\}?", " transpose " if idx == 0 else " transpuesta ", s)
    s = re.sub(r"\^\s*\{(.+?)\}", r" to the power \1 " if idx == 0 else r" a la \1 ", s)
    s = re.sub(r"\^\s*(-?\w)", r" to the power \1 " if idx == 0 else r" a la \1 ", s)
    s = re.sub(r"_\s*\{(.+?)\}", r" sub \1 " if idx == 0 else r" sub \1 ", s)
    s = re.sub(r"_\s*(\w)", r" sub \1 " if idx == 0 else r" sub \1 ", s)
    for command, words in sorted(SYMBOL_SPEECH.items(), key=lambda kv: -len(kv[0])):
        s = s.replace(command, f" {words[idx]} ")
    for name, words in GREEK_SPEECH.items():
        s = re.sub(r"\\" + name + r"\b", f" {words[idx]} ", s)
    s = re.sub(r"\\operatorname\{(.+?)\}", r" \1 ", s)
    s = re.sub(r"\\(?:mathbf|mathrm|mathcal|mathbb|text|textbf|boldsymbol|vec)\s*\{(.+?)\}", r" \1 ", s)
    s = re.sub(r"\\[a-zA-Z]+", " ", s)
    s = s.replace("=", " equals " if idx == 0 else " igual a ")
    s = s.replace("+", " plus " if idx == 0 else " más ")
    s = re.sub(r"(?<=[\w\)\]])\s*-\s*(?=[\w\(\[\\])", " minus " if idx == 0 else " menos ", s)
    s = s.replace("/", " over " if idx == 0 else " sobre ")
    s = s.replace("<", " less than " if idx == 0 else " menor que ")
    s = s.replace(">", " greater than " if idx == 0 else " mayor que ")
    for ch in "{}$&":
        s = s.replace(ch, " ")
    s = re.sub(r"\s+", " ", s).strip(" ,;")
    return s or tex


def extract_math(md_text: str) -> tuple[str, list[tuple[bool, str, str]]]:
    """Replace math with inert tokens; return the text and the collected blocks.

    Fenced code blocks and inline code spans are skipped so that a shell
    variable or a currency example is never mistaken for mathematics.
    """
    blocks: list[tuple[bool, str, str]] = []
    pending_alt: str | None = None
    out_lines: list[str] = []
    in_fence = False
    fence_marker = ""
    buffer: list[str] = []

    def flush_buffer() -> None:
        nonlocal buffer, pending_alt
        if not buffer:
            return
        chunk = "\n".join(buffer)
        buffer = []

        def take(match: re.Match[str], display: bool) -> str:
            nonlocal pending_alt
            tex = match.group(1).strip()
            alt = pending_alt or ""
            pending_alt = None
            blocks.append((display, tex, alt))
            return MATH_TOKEN.format(len(blocks) - 1)

        chunk = DISPLAY_MATH_RE.sub(lambda m: take(m, True), chunk)
        # Inline code spans are protected before inline math is considered.
        parts = re.split(r"(`+[^`]*`+)", chunk)
        for i, part in enumerate(parts):
            if i % 2 == 0:
                parts[i] = INLINE_MATH_RE.sub(lambda m: take(m, False), part)
        out_lines.append("".join(parts))

    for line in md_text.split("\n"):
        stripped = line.strip()
        if in_fence:
            if stripped.startswith(fence_marker):
                in_fence = False
            out_lines.append(line)
            continue
        if stripped.startswith("```") or stripped.startswith("~~~"):
            flush_buffer()
            in_fence = True
            fence_marker = stripped[:3]
            out_lines.append(line)
            continue
        alt_match = MATH_ALT_RE.match(line)
        if alt_match:
            flush_buffer()
            pending_alt = alt_match.group(1).strip()
            continue
        buffer.append(line)
    flush_buffer()
    return "\n".join(out_lines), blocks


def render_math_html(display: bool, tex: str, alt: str) -> str:
    label = alt or math_speech(tex, CURRENT_LOCALE)
    tag = "div" if display else "span"
    cls = "math math-display" if display else "math math-inline"
    return (
        f'<{tag} class="{cls}" role="math" aria-label="{html.escape(label)}" '
        f'data-tex="{html.escape(tex)}" data-display="{"1" if display else "0"}">'
        f'<code class="math-src">{html.escape(tex)}</code></{tag}>'
    )


def restore_math(html_text: str, blocks: list[tuple[bool, str, str]]) -> str:
    if not blocks:
        return html_text
    # A display block rendered as its own paragraph must not stay inside <p>.
    for index, (display, _tex, _alt) in enumerate(blocks):
        if display:
            token = MATH_TOKEN.format(index)
            html_text = html_text.replace(f"<p>{token}</p>", token)

    def swap(match: re.Match[str]) -> str:
        index = int(match.group(1))
        if index >= len(blocks):
            return match.group(0)
        return render_math_html(*blocks[index])

    return MATH_TOKEN_RE.sub(swap, html_text)


def search_text(html_body: str) -> str:
    """Search text keeps the readable alternative and drops the LaTeX source."""
    cleaned = re.sub(
        r'<(span|div) class="math[^"]*" role="math" aria-label="([^"]*)"[^>]*>.*?</\1>',
        lambda m: " " + html.unescape(m.group(2)) + " ",
        html_body,
        flags=re.DOTALL,
    )
    return strip_html(cleaned)


def md_to_html(md_text: str) -> str:
    stripped, blocks = extract_math(md_text)
    return restore_math(_render_markdown(stripped), blocks)


def _render_markdown(md_text: str) -> str:
    try:
        import markdown  # type: ignore

        return markdown.Markdown(
            extensions=["extra", "tables", "fenced_code", "sane_lists", "toc"],
            extension_configs={"toc": {"permalink": False, "slugify": lambda value, separator: slugify(value)}},
        ).convert(md_text)
    except Exception:
        return simple_markdown_to_html(md_text)


def simple_markdown_to_html(md_text: str) -> str:
    lines = md_text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    paragraph: list[str] = []
    code: list[str] = []
    in_code = False
    code_lang = ""

    def flush_paragraph() -> None:
        nonlocal paragraph
        if paragraph:
            out.append("<p>" + parse_inline(" ".join(line.strip() for line in paragraph)) + "</p>")
            paragraph = []

    i = 0
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        if stripped.startswith("```"):
            if in_code:
                out.append(f'<pre><code class="language-{html.escape(code_lang)}">{html.escape("\\n".join(code))}</code></pre>')
                code = []
                code_lang = ""
                in_code = False
            else:
                flush_paragraph()
                in_code = True
                code_lang = stripped[3:].strip()
            i += 1
            continue
        if in_code:
            code.append(line)
            i += 1
            continue
        if not stripped:
            flush_paragraph()
            i += 1
            continue
        heading = re.match(r"^(#{1,6})\s+(.+)$", stripped)
        if heading:
            flush_paragraph()
            level = len(heading.group(1))
            label = strip_markdown_inline(heading.group(2))
            out.append(f'<h{level} id="{slugify(label)}">{parse_inline(heading.group(2))}</h{level}>')
            i += 1
            continue
        if stripped.startswith(">"):
            flush_paragraph()
            quotes = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quotes.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote><p>" + parse_inline(" ".join(quotes)) + "</p></blockquote>")
            continue
        if is_table_start(lines, i):
            flush_paragraph()
            headers = split_table_row(lines[i])
            aligns = split_table_row(lines[i + 1])
            i += 2
            rows = []
            while i < len(lines) and "|" in lines[i]:
                rows.append(split_table_row(lines[i]))
                i += 1
            out.append(render_table(headers, aligns, rows))
            continue
        ul_match = re.match(r"^[-*+]\s+(.+)$", stripped)
        ol_match = re.match(r"^\d+\.\s+(.+)$", stripped)
        if ul_match or ol_match:
            flush_paragraph()
            tag = "ol" if ol_match else "ul"
            pattern = r"^\d+\.\s+(.+)$" if ol_match else r"^[-*+]\s+(.+)$"
            items: list[str] = []
            current: str | None = None
            while i < len(lines):
                s = lines[i].strip()
                m = re.match(pattern, s)
                if m:
                    if current is not None:
                        items.append(current)
                    current = m.group(1)
                    i += 1
                    continue
                # Lazy continuation: a wrapped line that is not a new block joins
                # the current item (mirrors how real Markdown treats soft wraps).
                if (current is not None and s and "|" not in s
                        and not s.startswith(("#", ">", "```", "- ", "* ", "+ "))
                        and not re.match(r"^\d+\.\s", s)):
                    current += " " + s
                    i += 1
                    continue
                break
            if current is not None:
                items.append(current)
            out.append(f"<{tag}>" + "".join("<li>" + parse_inline(it) + "</li>" for it in items) + f"</{tag}>")
            continue
        paragraph.append(line)
        i += 1
    flush_paragraph()
    return "\n".join(out)


def is_table_start(lines: list[str], i: int) -> bool:
    if i + 1 >= len(lines) or "|" not in lines[i]:
        return False
    return bool(re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", lines[i + 1]))


def split_table_row(row: str) -> list[str]:
    return [cell.strip() for cell in row.strip().strip("|").split("|")]


def render_table(headers: list[str], aligns: list[str], rows: list[list[str]]) -> str:
    head = "".join(f"<th>{parse_inline(cell)}</th>" for cell in headers)
    body_rows = []
    for row in rows:
        body_rows.append("<tr>" + "".join(f"<td>{parse_inline(cell)}</td>" for cell in row) + "</tr>")
    return "<table><thead><tr>" + head + "</tr></thead><tbody>" + "".join(body_rows) + "</tbody></table>"


def parse_inline(text: str) -> str:
    code_tokens: list[str] = []

    def code_sub(match: re.Match) -> str:
        code_tokens.append(f"<code>{html.escape(match.group(1))}</code>")
        return f"@@CODE{len(code_tokens)-1}@@"

    text = re.sub(r"`([^`]+)`", code_sub, text)
    safe = html.escape(text, quote=False)
    safe = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", lambda m: f'<img src="{html.escape(m.group(2), quote=True)}" alt="{html.escape(m.group(1), quote=True)}">', safe)
    safe = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{html.escape(html.unescape(m.group(2)), quote=True)}">{m.group(1)}</a>', safe)
    safe = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", safe)
    safe = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", safe)
    for idx, token in enumerate(code_tokens):
        safe = safe.replace(f"@@CODE{idx}@@", token)
    return safe


def strip_markdown_inline(text: str) -> str:
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*_~#>`]", "", text)
    return html.unescape(text).strip()


def strip_markdown(text: str) -> str:
    text = FRONTMATTER_RE.sub("", text)
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = WIKILINK_RE.sub(lambda m: m.group(2) or m.group(1).split("/")[-1], text)
    text = re.sub(r"^#{1,6}\s+.*$", "", text, flags=re.MULTILINE)
    text = TAG_RE.sub(r"\1", text)
    return normalize_ws(text)


def first_content_paragraph(md_text: str) -> str:
    cleaned = strip_markdown(md_text)
    for block in re.split(r"\n\s*\n", cleaned):
        block = normalize_ws(block)
        if len(block) >= 40:
            return block
    return cleaned[:180]


def strip_html(value: str) -> str:
    return re.sub(r"<[^>]+>", " ", value)


def normalize_ws(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def truncate(value: str, limit: int = 165) -> str:
    value = normalize_ws(value)
    if len(value) <= limit:
        return value
    clipped = value[: limit - 1]
    if " " in clipped:
        clipped = clipped.rsplit(" ", 1)[0]
    return clipped.rstrip(".,;:-") + "..."


def slugify(value: str) -> str:
    value = strip_markdown_inline(value).lower()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-") or "section"


def compute_asset_version() -> str:
    h = hashlib.sha1()
    for path in (STATIC / "assets" / "atlas.css", STATIC / "assets" / "search.js", STATIC / "favicon.svg"):
        if path.exists():
            h.update(path.read_bytes())
    return h.hexdigest()[:10]


def copy_static_assets() -> None:
    if not STATIC.exists():
        return
    for path in STATIC.rglob("*"):
        if path.is_dir():
            continue
        target = OUT / path.relative_to(STATIC)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)


def write_manifest() -> None:
    manifest = {
        "name": SITE_NAME,
        "short_name": SITE_SHORT_NAME,
        "description": SITE_DESCRIPTION,
        "start_url": "./",
        "display": "standalone",
        "background_color": "#0A0B12",
        "theme_color": THEME_COLOR,
        "icons": [
            {"src": "favicon.svg", "sizes": "any", "type": "image/svg+xml"},
            {"src": "assets/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
            {"src": "assets/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        ],
    }
    (OUT / "site.webmanifest").write_text(json.dumps(manifest, indent=2), encoding="utf-8")


def xml_escape(value: str) -> str:
    return html.escape(value, quote=True)


def write_sitemap(notes: list[Note]) -> None:
    build_date = "2026-07-24"
    pages: list[tuple[str, str]] = [(SITE_URL + "/", build_date)]
    pages.extend((f"{SITE_URL}/{loc}/", build_date) for loc in LOCALES)
    for note in notes:
        for loc in LOCALES:
            if not has_real_translation(note, loc):
                continue
            lastmod = note_last_modified(note)
            if loc != DEFAULT_LOCALE:
                overlay = CONTENT_ROOT / loc / note.rel_path
                if overlay.exists():
                    fm, _ = parse_frontmatter(overlay.read_text(encoding="utf-8"))
                    lastmod = str(fm.get("updated") or lastmod)
            pages.append((locale_url(note, loc), lastmod))
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for url, lastmod in pages:
        lines.append("  <url>")
        lines.append(f"    <loc>{xml_escape(url)}</loc>")
        lines.append(f"    <lastmod>{html.escape(lastmod)}</lastmod>")
        lines.append("  </url>")
    lines.append("</urlset>\n")
    (OUT / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8")


def write_robots() -> None:
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {absolute_site_url('sitemap.xml')}\n", encoding="utf-8")


def write_language_landing() -> None:
    global CURRENT_LOCALE
    CURRENT_LOCALE = DEFAULT_LOCALE
    links = "".join(f'<a class="lang-choice" href="{loc}/" hreflang="{loc}">{html.escape(LOCALE_NAME[loc])}</a>' for loc in LOCALES)
    alts = "\n".join(f'<link rel="alternate" hreflang="{loc}" href="{SITE_URL}/{loc}/">' for loc in LOCALES)
    html_doc = f"""<!doctype html>
<html lang="{DEFAULT_LOCALE}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(SITE_NAME)}</title>
<meta name="description" content="{html.escape(SITE_DESCRIPTION)}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="{SITE_URL}/">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<meta name="theme-color" content="{THEME_COLOR}">
<style>
html,body{{height:100%;margin:0}}body{{display:grid;place-items:center;background:#0A0B12;color:#ECEAF4;font-family:Inter,system-ui,sans-serif;padding:24px}}.landing{{display:grid;gap:18px;text-align:center}}.landing-sub{{color:#9A90F0;font-family:ui-monospace,SFMono-Regular,monospace;font-weight:800;letter-spacing:.08em;text-transform:uppercase}}h1{{font-size:2rem;margin:0}}.lang-choices{{display:flex;gap:10px;justify-content:center;flex-wrap:wrap}}.lang-choice{{color:#ECE8DE;text-decoration:none;border:1px solid #343C45;background:#171C22;padding:10px 18px;border-radius:6px;font-weight:800}}.lang-choice:hover{{border-color:#C89A3D;color:#C89A3D}}
</style>
<script>
(function(){{var locales={json.dumps(list(LOCALES))};var saved;try{{saved=localStorage.getItem('preferred-locale')}}catch(e){{}}var nav=(navigator.language||'en').slice(0,2).toLowerCase();var pick=(saved&&locales.indexOf(saved)>=0)?saved:(locales.indexOf(nav)>=0?nav:'{DEFAULT_LOCALE}');location.replace(pick+'/');}})();
</script>
</head>
<body><main class="landing"><div class="landing-sub">{html.escape(t("landing_sub"))}</div><h1>{html.escape(t("landing_title"))}</h1><div class="lang-choices">{links}</div></main></body>
</html>
"""
    (OUT / "index.html").write_text(html_doc, encoding="utf-8")


def redirect_html(target: str) -> str:
    target_attr = html.escape(target, quote=True)
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<title>Redirecting...</title><link rel="canonical" href="{target_attr}">'
        '<meta name="robots" content="noindex, follow">'
        f'<meta http-equiv="refresh" content="0; url={target_attr}">'
        f'<script>location.replace({json.dumps(target)});</script></head>'
        f'<body>Redirecting to <a href="{target_attr}">{target_attr}</a>.</body></html>'
    )


def write_redirect_stubs(notes: list[Note]) -> None:
    for note in notes:
        target_path = OUT / note.rel_path.with_suffix(".html")
        if target_path.exists():
            continue
        target_path.parent.mkdir(parents=True, exist_ok=True)
        target_path.write_text(redirect_html(locale_url(note, DEFAULT_LOCALE)), encoding="utf-8")


ICON_PATHS = {
    "arrow": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "chart": '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>',
    "chip": '<rect x="5" y="5" width="14" height="14" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v3M15 2v3M9 19v3M15 19v3M2 9h3M2 15h3M19 9h3M19 15h3"/>',
    "code": '<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>',
    "chevron": '<polyline points="6 9 12 15 18 9"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/>',
    "github": '<path fill="currentColor" stroke="none" d="M12 .5C5.7.5.7 5.6.7 12c0 5.1 3.3 9.4 7.9 10.9.6.1.8-.3.8-.6v-2c-3.2.7-3.9-1.4-3.9-1.4-.5-1.3-1.3-1.7-1.3-1.7-1-.7.1-.7.1-.7 1.2.1 1.8 1.2 1.8 1.2 1 1.8 2.7 1.3 3.4 1 .1-.8.4-1.3.7-1.6-2.6-.3-5.2-1.3-5.2-5.7 0-1.3.5-2.3 1.2-3.1-.1-.3-.5-1.5.1-3.1 0 0 1-.3 3.2 1.2a11 11 0 0 1 5.8 0c2.2-1.5 3.2-1.2 3.2-1.2.6 1.6.2 2.8.1 3.1.7.8 1.2 1.8 1.2 3.1 0 4.4-2.7 5.4-5.3 5.7.4.4.8 1.1.8 2.1v3.1c0 .3.2.7.8.6 4.6-1.5 7.9-5.8 7.9-10.9C23.3 5.6 18.3.5 12 .5z"/>',
    "home": '<path d="M3 11 12 3l9 8"/><path d="M5 10v10h14V10"/>',
    "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
    "layout": '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>',
    "menu": '<path d="M4 6h16M4 12h16M4 18h16"/>',
    "moon": '<path d="M21 12.8A9 9 0 1 1 11.2 3 7 7 0 0 0 21 12.8z"/>',
    "nodes": '<circle cx="6" cy="6" r="3"/><circle cx="18" cy="7" r="3"/><circle cx="12" cy="18" r="3"/><path d="M8.6 7.4 15.4 6.6M7.5 8.5 10.5 15.5M16.5 9.5 13.5 15.5"/>',
    "playbook": '<path d="M8 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h3"/><path d="M16 3h3a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-3"/><path d="m10 8 4 4-4 4"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "spark": '<path d="M13 2 3 14h7l-1 8 10-12h-7z"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M6.3 17.7l-1.4 1.4M19.1 4.9l-1.4 1.4"/>',
    "terminal": '<polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/>',
    "workflow": '<rect x="3" y="4" width="6" height="6" rx="1"/><rect x="15" y="14" width="6" height="6" rx="1"/><path d="M9 7h3a3 3 0 0 1 3 3v4"/>',
    "pulse": '<path d="M2 15h4v-6h3v9h3v-12h3v6h3v-4h4"/>',
    "root": '<circle cx="12" cy="5" r="2.5"/><circle cx="5" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="M12 7.5v4M12 11.5 5 16.5M12 11.5l7 5"/>',
    "proof": '<path d="M12 2 4 6v6c0 5 3.5 8 8 10 4.5-2 8-5 8-10V6z"/><path d="m8 12 2.5 2.5L16 9"/>',
    "monitor": '<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M6 11h3l2-4 3 7 2-3h2"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "grid": '<path d="M3 3h18v18H3z"/><path d="M9 3v18M15 3v18M3 9h18M3 15h18"/>',
    "sets": '<circle cx="9" cy="12" r="6"/><circle cx="15" cy="12" r="6"/>',
    "vector": '<path d="M4 20 18 6"/><polyline points="11 6 18 6 18 13"/><circle cx="4" cy="20" r="1.6"/>',
    "basis": '<path d="M4 20h14M4 20V6"/><polyline points="14 16 18 20 14 24" transform="translate(0,-4)"/><polyline points="0 10 4 6 8 10"/><path d="M4 20 13 11"/>',
    "transform": '<path d="M3 21V9h8"/><path d="M13 15h8v6h-8z" transform="rotate(-14 17 18)"/><path d="M3 9 9 3"/><polyline points="5 3 9 3 9 7"/>',
    "matrix": '<path d="M7 3H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h2"/><path d="M17 3h2a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2h-2"/><circle cx="9.5" cy="9" r="1"/><circle cx="14.5" cy="9" r="1"/><circle cx="9.5" cy="15" r="1"/><circle cx="14.5" cy="15" r="1"/>',
    "elimination": '<path d="M3 6h18M3 12h18M3 18h18"/><path d="M8 3 5 21"/><circle cx="17" cy="6" r="1.4"/><circle cx="15" cy="12" r="1.4"/>',
    "subspace": '<path d="M3 20 21 8"/><path d="M3 12h18" opacity=".55"/><circle cx="12" cy="14" r="2"/><path d="m12 14 4-8"/>',
    "volume": '<path d="M3 18 9 6h12l-6 12z"/><path d="M9 6 3 18"/><path d="M11.5 12h1.2"/>',
    "angle": '<path d="M4 20h16"/><path d="M4 20 17 5"/><path d="M4 20a10 10 0 0 0 7-3"/>',
    "projection": '<path d="M3 19h18"/><path d="M7 19 16 5"/><path d="M16 5v14"/><path d="M14 17h2v2"/>',
    "eigen": '<path d="M3 21 21 3"/><path d="M6 18 14 10" stroke-width="3"/><path d="M5 9 13 17" opacity=".55"/><circle cx="3" cy="21" r="1.4"/>',
    "spectrum": '<path d="M3 20h18"/><path d="M6 20v-5M10 20v-10M14 20v-7M18 20v-13"/>',
    "svd": '<circle cx="12" cy="12" r="8"/><ellipse cx="12" cy="12" rx="8" ry="3.4" transform="rotate(-28 12 12)"/><path d="M4.6 8.4 19.4 15.6" opacity=".5"/>',
    "compress": '<path d="M4 4h16v16H4z"/><path d="M8 8h8v8H8z" opacity=".55"/><path d="M11 11h2v2h-2z"/>',
    "hyperspace": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5.5" opacity=".6"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M18.4 5.6l-2.1 2.1M7.7 16.3l-2.1 2.1"/>',
    "embedding": '<circle cx="7" cy="8" r="1.6"/><circle cx="9.5" cy="12" r="1.6"/><circle cx="6.5" cy="14.5" r="1.6"/><circle cx="17" cy="7" r="1.6"/><circle cx="18" cy="16" r="1.6"/><path d="M7 8.5 9 11M9.5 13.6 7 13.4"/><path d="M3 21h18" opacity=".4"/>',
    "sparse": '<path d="M4 4h16v16H4z"/><path d="M4 9h16M4 14h16M9 4v16M14 4v16" opacity=".4"/><circle cx="6.5" cy="6.5" r="1.1"/><circle cx="16.5" cy="11.5" r="1.1"/><circle cx="11.5" cy="16.5" r="1.1"/>',
    "tolerance": '<path d="M3 12h4M17 12h4"/><path d="M7 8v8M17 8v8"/><path d="M10 12h4" opacity=".5"/><circle cx="12" cy="12" r="1.4"/>',
}


def icon_svg(name: str, cls: str = "") -> str:
    class_attr = f' class="{html.escape(cls)}"' if cls else ""
    paths = ICON_PATHS.get(name, ICON_PATHS["file"])
    fill = ' fill="none"'
    if name == "github":
        fill = ""
    return f'<svg{class_attr} viewBox="0 0 24 24"{fill} stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{paths}</svg>'


def build_locale(notes: list[Note], tree: dict[str, dict[str, list[Note]]], by_slug: dict[str, list[Note]], by_path: dict[str, Note]) -> tuple[int, int, list[dict]]:
    pages = 0
    unresolved = 0
    search_entries: list[dict] = []
    for base_note in notes:
        note, fallback = localized_note(base_note)
        rewritten = rewrite_links(note.body_md, note, by_slug, by_path)
        unresolved += rewritten.count("unresolved-link")
        body = md_to_html(rewritten)
        if fallback and CURRENT_LOCALE != DEFAULT_LOCALE:
            body = f'<div class="translation-pending" role="note">{html.escape(t("translation_pending"))}</div>\n' + body
        sidebar = render_sidebar(tree, note)
        page = render_page(note, body, sidebar, tree, notes)
        note.out_path.parent.mkdir(parents=True, exist_ok=True)
        note.out_path.write_text(page, encoding="utf-8")
        slug = branch_slug(note)
        search_entries.append(
            {
                "title": note.title,
                "url": note.url,
                "section": note.section,
                "branch": branch_label(slug) if slug else t("bc_ai"),
                "group": group_label(branch_group(slug)) if slug else t("reference_system"),
                "kind": page_kind(note),
                "tags": note.tags,
                "description": note_description(note),
                "keywords": page_keywords(note),
                "text": search_text(body)[:2200],
                "content_language": note.content_locale,
                "translation_status": "fallback" if fallback else "native",
            }
        )
        pages += 1

    home = Note(
        section="", rel_path=Path("index.md"), title=t("home_title"), slug="index",
        body_md="", frontmatter={}, source_path=None, content_locale=CURRENT_LOCALE,
    )
    home_body = build_home(tree, notes)
    sidebar = render_sidebar(tree, home)
    home.out_path.parent.mkdir(parents=True, exist_ok=True)
    home.out_path.write_text(render_page(home, home_body, sidebar, tree, notes), encoding="utf-8")
    (loc_root() / "search.json").write_text(json.dumps(search_entries, ensure_ascii=False), encoding="utf-8")
    return pages + 1, unresolved, search_entries


ASSET_VER = "0"


def validate_taxonomy(notes: list[Note]) -> int:
    """Reject structural drift before replacing the generated site."""
    errors: list[str] = []
    required_frontmatter = {"title", "description", "tags", "order", "updated", "featured", "draft"}
    required_root_slugs = {
        "index", "start-here", "must-know",
        "notation-registry", "theorem-registry", "invariant-registry",
        "misconception-registry", "spectra-roadmap",
        "phase-00-orientation", "phase-01-language-proof-and-structure",
        "phase-02-vector-spaces", "phase-03-linear-maps-and-matrices",
        "phase-04-structure-and-geometry", "phase-05-spectral-theory",
        "phase-06-applied-geometry-and-computation", "phase-always-on",
    }

    if set(BRANCHES_ES) != set(BRANCHES):
        missing = sorted(set(BRANCHES) - set(BRANCHES_ES))
        extra = sorted(set(BRANCHES_ES) - set(BRANCHES))
        errors.append(f"BRANCHES_ES parity failure (missing={missing}, extra={extra})")
    for slug, meta in BRANCHES.items():
        if meta.get("group") not in PHASE_KEYS:
            errors.append(f"branch '{slug}' has group '{meta.get('group')}' with no matching phase")
        planned = meta.get("planned_notes")
        if not isinstance(planned, int) or not 7 <= planned <= 10:
            errors.append(f"branch '{slug}' planned_notes must be an integer from 7 to 10")
    content_branches = {branch_slug(n) for n in notes if branch_slug(n)}
    for slug in sorted(content_branches):
        if slug not in BRANCHES:
            errors.append(f"content folder '{SECTION}/{slug}/' has no BRANCHES entry")
    for slug in BRANCHES:
        if slug not in content_branches:
            errors.append(f"branch '{slug}' is configured but has no content")
        indexes = [note for note in notes if branch_slug(note) == slug and note.rel_path.name == "index.md"]
        if len(indexes) != 1:
            errors.append(f"branch '{slug}' must have exactly one index.md (found {len(indexes)})")
        else:
            index_note = indexes[0]
            headings = {heading.strip().lower() for heading in re.findall(r"(?m)^##\s+(.+?)\s*$", index_note.body_md)}
            required_headings = {
                "introduction", "why it matters", "mental model",
                "questions this branch answers", "scope", "out of scope",
                "dependencies", "candidate note roadmap", "spectra milestone",
                "key theorems", "initial invariants", "numerical failure modes",
                "misconceptions addressed", "primary sources",
            }
            missing_headings = required_headings - headings
            if missing_headings:
                errors.append(f"branch '{slug}' index missing headings {sorted(missing_headings)}")
            roadmap_match = re.search(
                r"(?ims)^##\s+Candidate Note Roadmap\s*$\n(.*?)(?=^##\s+|\Z)",
                index_note.body_md,
            )
            if not roadmap_match:
                errors.append(f"branch '{slug}' index has no candidate roadmap block")
            else:
                roadmap = roadmap_match.group(1)
                candidates = re.findall(r"(?m)^-\s+`([^`]+)`\s+—\s+", roadmap)
                # Read the count from this branch, not from whatever `meta`
                # the earlier configuration loop happened to leave bound.
                planned = int(BRANCHES[slug].get("planned_notes", 0))
                if len(candidates) != planned:
                    errors.append(f"branch '{slug}' roadmap must contain exactly {planned} candidate notes (found {len(candidates)})")
                if len(candidates) != len(set(candidates)):
                    errors.append(f"branch '{slug}' roadmap contains duplicate candidate slugs")
                if "[[" in roadmap:
                    errors.append(f"branch '{slug}' roadmap must not wikilink unimplemented candidate notes")
            if not re.search(r"(?i)\*\*Connects to:\*\*", index_note.body_md):
                errors.append(f"branch '{slug}' index is missing an explicit Connects to line")

    section_root = [note for note in notes if note.section == SECTION and len(note.rel_path.parts) == 2]
    root_slugs = {note.slug for note in section_root}
    if root_slugs != required_root_slugs:
        errors.append(
            f"root orientation set mismatch (missing={sorted(required_root_slugs - root_slugs)}, "
            f"extra={sorted(root_slugs - required_root_slugs)})"
        )
    for phase in PHASES:
        expected = Path(str(phase["href"])).with_suffix(".md")
        if not any(note.rel_path == expected for note in notes):
            errors.append(f"phase target is missing: {expected}")
        for key in (f'tag_{phase["key"]}', f'intent_{phase["key"]}'):
            for loc in LOCALES:
                if not UI_STRINGS.get(loc, {}).get(key):
                    errors.append(f"UI string '{key}' missing for locale '{loc}'")

    if tuple(step["version"] for step in SPINE_ROADMAP) != tuple(f"v{i}" for i in range(17)):
        errors.append("SPINE_ROADMAP must contain exactly v0 through v16 in order")
    for slug in SPINE_BRANCHES:
        if slug not in BRANCHES:
            errors.append(f"unknown SPINE_BRANCHES slug: {slug}")
    for step in SPINE_ROADMAP:
        for slug in step["branches"]:
            if slug not in BRANCHES:
                errors.append(f"roadmap {step['version']} references unknown branch: {slug}")

    featured = 0
    for note in notes:
        missing = required_frontmatter - set(note.frontmatter)
        if missing:
            errors.append(f"{note.source_path}: missing frontmatter keys {sorted(missing)}")
        h1 = title_from_markdown(note.body_md, "")
        if not h1:
            errors.append(f"{note.source_path}: missing H1")
        elif h1 != note.title:
            errors.append(f"{note.source_path}: H1 '{h1}' does not match title '{note.title}'")
        if not isinstance(note.frontmatter.get("description"), str) or not str(note.frontmatter.get("description", "")).strip():
            errors.append(f"{note.source_path}: description must be non-empty")
        if not isinstance(note.frontmatter.get("tags"), list) or not note.frontmatter.get("tags"):
            errors.append(f"{note.source_path}: tags must be a non-empty list")
        if not str(note.frontmatter.get("order", "")).isdigit():
            errors.append(f"{note.source_path}: order must be a non-negative integer")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(note.frontmatter.get("updated", ""))):
            errors.append(f"{note.source_path}: updated must be YYYY-MM-DD")
        for boolean_key in ("featured", "draft"):
            if not isinstance(note.frontmatter.get(boolean_key), bool):
                errors.append(f"{note.source_path}: {boolean_key} must be an explicit boolean")
        if note.frontmatter.get("featured") is True:
            featured += 1
    if featured > 1:
        errors.append(f"at most one page may be featured (found {featured})")

    canonical_paths = {note.rel_path for note in notes}
    for loc in LOCALES:
        if loc == DEFAULT_LOCALE:
            continue
        overlay_root = CONTENT_ROOT / loc / SECTION
        for overlay in sorted(overlay_root.rglob("*.md")) if overlay_root.exists() else []:
            rel = overlay.relative_to(CONTENT_ROOT / loc)
            if rel not in canonical_paths:
                errors.append(f"orphan translation overlay: {overlay}")
            fm, body = parse_frontmatter(overlay.read_text(encoding="utf-8"))
            if str(fm.get("translation", "")).strip().lower() != "stale":
                missing = required_frontmatter - set(fm)
                if missing:
                    errors.append(f"{overlay}: missing frontmatter keys {sorted(missing)}")
                if not body.strip():
                    errors.append(f"{overlay}: non-stale overlay has no body")
                overlay_title = str(fm.get("title", "")).strip()
                overlay_h1 = title_from_markdown(body, "")
                if not overlay_h1:
                    errors.append(f"{overlay}: missing H1")
                elif overlay_h1 != overlay_title:
                    errors.append(f"{overlay}: H1 '{overlay_h1}' does not match title '{overlay_title}'")
                if not isinstance(fm.get("tags"), list) or not fm.get("tags"):
                    errors.append(f"{overlay}: tags must be a non-empty list")
                if not str(fm.get("order", "")).isdigit():
                    errors.append(f"{overlay}: order must be a non-negative integer")
                if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(fm.get("updated", ""))):
                    errors.append(f"{overlay}: updated must be YYYY-MM-DD")
                for boolean_key in ("featured", "draft"):
                    if not isinstance(fm.get(boolean_key), bool):
                        errors.append(f"{overlay}: {boolean_key} must be an explicit boolean")

    for message in errors:
        print(f"[error] {message}", file=sys.stderr)
    return len(errors)


def main() -> int:
    global ASSET_VER, CURRENT_LOCALE
    ASSET_VER = compute_asset_version()
    notes = load_notes()
    if not notes:
        print("[error] loaded 0 notes; refusing to clear site/.", file=sys.stderr)
        return 1
    taxonomy_errors = validate_taxonomy(notes)
    if taxonomy_errors:
        print(f"[error] taxonomy validation failed with {taxonomy_errors} error(s); site/ was not replaced.", file=sys.stderr)
        return 1
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True, exist_ok=True)

    by_slug, by_path = build_slug_index(notes)
    tree = build_sidebar_tree(notes)
    total_pages = 0
    total_unresolved = 0
    for loc in LOCALES:
        CURRENT_LOCALE = loc
        pages, unresolved, _ = build_locale(notes, tree, by_slug, by_path)
        total_pages += pages
        total_unresolved += unresolved

    CURRENT_LOCALE = DEFAULT_LOCALE
    copy_static_assets()
    write_manifest()
    write_sitemap(notes)
    write_robots()
    write_language_landing()
    write_redirect_stubs(notes)
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    atomic_count = sum(
        1 for note in notes
        if len(note.rel_path.parts) == 3 and note.rel_path.name != "index.md"
    )
    planned_candidates = sum(int(meta.get("planned_notes", 0)) for meta in BRANCHES.values())
    fallback_count = sum(1 for note in notes for loc in LOCALES if loc != DEFAULT_LOCALE and not has_real_translation(note, loc))
    print(
        f"Built {total_pages} localized pages from {len(notes)} canonical pages into {OUT} "
        f"(atomic notes: {atomic_count}, planned candidates: {planned_candidates}, "
        f"translation fallbacks: {fallback_count}, unresolved links: {total_unresolved})."
    )
    if total_unresolved:
        print("[error] unresolved internal links are a hard build failure.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
