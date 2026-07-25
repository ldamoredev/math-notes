---
title: Spectra Linear Algebra Engine — Roadmap
description: A linear algebra engine built from the axioms to embeddings, where every result is proven, computed and stress-tested numerically.
tags: [linear-algebra, spectra, roadmap]
order: 7
updated: 2026-07-24
featured: false
draft: false
---

# Spectra Linear Algebra Engine — Roadmap

Spectra is the spine project of this atlas: an educational linear algebra engine written from scratch in TypeScript, with zero linear-algebra dependencies, that grows across seventeen milestones from the vector space axioms into a working semantic retrieval engine. That arc is deliberate. It closes exactly the curiosity that started this atlas.

## The rule every milestone obeys

A milestone is not finished when the code runs. It is finished when it declares the mathematical objects it introduces, the formal definitions, the theorems involved, the proofs required, the geometric intuition, the implementation, the verifiable invariants as property tests, the computational complexity, the expected numerical behaviour, the numerical failure mode, the verification oracle, and the evidence.

## Method: prove it, build it, break it

1. **Prove it.** State the theorem, name every hypothesis, and prove it — or declare the proof deferred and say to which source.
2. **Build it.** Implement it from the definitions, with no linear-algebra library. The implementation is the evidence that the definition was understood.
3. **Break it.** Find the input where the exact identity stops holding in floating point, and explain why it failed there.

Every theorem milestone must reach step three.

## Conceptual architecture

```text
Scalars and Fields
   ↓
Vectors and Vector Spaces
   ↓
Bases and Coordinates
   ↓
Linear Maps
   ↓
Matrix Representations
   ├── Elimination and Factorization
   ├── Subspace Analysis
   ├── Inner Product Geometry
   └── Spectral Decomposition
   ↓
Numerical Kernel
   ├── Condition Estimation
   ├── Error Analysis
   └── Tolerance Policy
   ↓
Applications
   ├── Least Squares
   ├── PCA and Low-Rank
   └── Embedding and Retrieval Engine
   ↓
Verification Harness
```

One modular monorepo, not one package per box. Processes are split only for a stated pedagogical reason.

## Milestones

### v0 — Scalars, vectors and the axioms

- **Modules:** Field abstraction over exact rationals and floats, generic vector type, the eight axioms as property tests, non-obvious spaces.
- **Theorems:** Uniqueness of the zero vector; uniqueness of additive inverses; 0·v = 0.
- **Invariant:** The eight axioms hold exactly over ℚ; float addition already violates associativity.
- **Numerical failure mode:** Dimension mismatch, silent coercion between fields, and float non-associativity mistaken for a bug.
- **Artifact:** Spectra v0 kernel with an executable axiom suite over two fields.
- **Branches:** [[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectors, Vector Spaces & Axioms]] · [[linear-algebra/sets-functions-relations-and-structure/index|Sets, Functions, Relations & Structure]]

### v1 — Span, independence, basis and coordinates

- **Modules:** Span, independence test, basis extraction, dimension, coordinate vectors, change-of-basis matrices, round-trips.
- **Theorems:** Steinitz exchange lemma; every basis of a finite-dimensional space has the same cardinality.
- **Invariant:** Coordinates round-trip exactly over ℚ; a basis of an n-dimensional space has exactly n elements; change of basis is invertible.
- **Numerical failure mode:** Near-dependent vectors declared independent because the pivot tolerance was never stated.
- **Artifact:** Spectra v1 basis engine with exact and floating-point backends.
- **Branches:** [[linear-algebra/span-independence-basis-and-dimension/index|Span, Independence, Basis & Dimension]] · [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordinates, Change of Basis & Similarity]]

### v2 — Linear maps and matrix representation

- **Modules:** Linear maps as first-class functions, linearity checked by property testing, matrix derived from the action on a basis, composition, similarity.
- **Theorems:** A linear map is determined by its values on a basis; matrix multiplication is the composition of maps.
- **Invariant:** T(ax + by) = aT(x) + bT(y); matrix(T ∘ S) = matrix(T) · matrix(S); a representation without a declared basis is rejected.
- **Numerical failure mode:** A matrix passed between two modules that assumed different bases.
- **Artifact:** Spectra v2 representation layer where every matrix carries its basis.
- **Branches:** [[linear-algebra/linear-maps-and-their-matrices/index|Linear Maps & Their Matrices]] · [[linear-algebra/matrix-algebra-composition-and-inverses/index|Matrix Algebra, Composition & Inverses]]

### v3 — Elimination, LU and solving

- **Modules:** Gaussian elimination, partial pivoting, LU and PLU, forward and backward substitution, singularity detection, measured cost.
- **Theorems:** Existence of an LU factorization with partial pivoting; growth factor bounds.
- **Invariant:** PA = LU within a declared tolerance; the residual ‖Ax − b‖ is reported, never assumed to be zero.
- **Numerical failure mode:** An ill-conditioned system whose numerical solution is garbage while the residual still looks small.
- **Artifact:** Spectra v3 solver with a pivoting comparison harness.
- **Branches:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]]

### v4 — Rank, nullspace and the four subspaces

- **Modules:** Reduced row echelon form, rank, a basis for the nullspace, column space, row space, left nullspace, orthogonality relations.
- **Theorems:** Rank-nullity theorem; the fundamental theorem of linear algebra.
- **Invariant:** rank + nullity = number of columns; row space ⟂ nullspace; column space ⟂ left nullspace; numerical rank declares its tolerance.
- **Numerical failure mode:** Rank computed from exact zero tests on floating-point pivots.
- **Artifact:** Spectra v4 subspace analyzer with a tolerance-parameterized rank.
- **Branches:** [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]]

### v5 — Determinant as volume

- **Modules:** Determinant through LU, oriented volume interpretation, multiplicativity, elementary-operation effects, cofactor expansion as a corollary.
- **Theorems:** Uniqueness of the alternating multilinear normalized form; multiplicativity of the determinant.
- **Invariant:** det(AB) = det(A)det(B); det(Aᵀ) = det(A); a row swap flips the sign; det(A) = 0 exactly when A is singular.
- **Numerical failure mode:** Scaling a matrix by 0.1 to drive its determinant near zero while its condition number never changes.
- **Artifact:** Spectra v5 determinant module with an explicit anti-cofactor benchmark.
- **Branches:** [[linear-algebra/determinants-volume-and-orientation/index|Determinants, Volume & Orientation]]

### v6 — Inner products, norms and orthogonality

- **Modules:** Abstract inner product, L1/L2/L∞/Frobenius norms, angle and cosine similarity, classical and modified Gram-Schmidt, orthogonal matrices.
- **Theorems:** Cauchy-Schwarz inequality; Pythagoras for orthogonal vectors; orthogonal matrices are isometries.
- **Invariant:** Cauchy-Schwarz and the triangle inequality hold; orthogonal matrices preserve the 2-norm; ‖QᵀQ − I‖ stays below an algorithm-dependent declared tolerance.
- **Numerical failure mode:** Classical Gram-Schmidt losing orthogonality on nearly dependent columns while modified Gram-Schmidt survives.
- **Artifact:** Spectra v6 orthogonality kit that measures loss of orthogonality instead of assuming it away.
- **Branches:** [[linear-algebra/inner-products-norms-and-orthogonality/index|Inner Products, Norms & Orthogonality]]

### v7 — Projection, least squares and QR

- **Modules:** Orthogonal projection onto a subspace, projection matrices, normal equations, QR by Gram-Schmidt and Householder, least squares through QR.
- **Theorems:** Existence and uniqueness of the orthogonal projection; the least-squares normal equations; Householder QR backward stability.
- **Invariant:** P² = P; P = Pᵀ; the residual is orthogonal to the column space; QR beats the normal equations on ill-conditioned input.
- **Numerical failure mode:** Normal equations squaring the condition number and destroying half the available digits.
- **Artifact:** Spectra v7 least-squares engine with a side-by-side conditioning study.
- **Branches:** [[linear-algebra/projections-least-squares-and-qr/index|Projections, Least Squares & QR]]

### v8 — Numerical reality

- **Modules:** Machine epsilon, induced matrix norms, condition number and its estimation, forward and backward error, catastrophic cancellation, the project tolerance policy.
- **Theorems:** Backward error analysis of substitution; the condition number as an error amplification bound.
- **Invariant:** Every numerical comparison declares a tolerance, a norm, and a justification in terms of ε and the condition number.
- **Numerical failure mode:** The Hilbert matrix: a computed solution that is entirely wrong while every residual looks acceptable.
- **Artifact:** Spectra v8 numerical kernel, applied retroactively from v0 onward.
- **Branches:** [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]]

### v9 — Eigenvalues and eigenvectors

- **Modules:** Invariant directions, characteristic polynomial, power iteration, inverse iteration, the QR algorithm, algebraic and geometric multiplicity, defective matrices.
- **Theorems:** Existence of an eigenvalue over ℂ; geometric multiplicity ≤ algebraic multiplicity; similarity preserves the spectrum.
- **Invariant:** ‖Av − λv‖ stays within tolerance; trace(A) equals the sum of eigenvalues; det(A) equals their product; similar matrices share eigenvalues.
- **Numerical failure mode:** Computing eigenvalues from the characteristic polynomial and watching the roots move under rounding.
- **Artifact:** Spectra v9 eigensolver with convergence and residual reporting.
- **Branches:** [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Eigenvalues, Eigenvectors & Diagonalization]]

### v10 — Diagonalization, spectral theorem and quadratic forms

- **Modules:** Diagonalizability conditions, the spectral theorem for symmetric matrices, orthogonal diagonalization, quadratic forms, definiteness, Cholesky, principal axes.
- **Theorems:** Spectral theorem for real symmetric matrices; Sylvester's criterion; the Rayleigh quotient variational characterization.
- **Invariant:** Symmetric implies real eigenvalues and an orthonormal eigenbasis; ‖A − QΛQᵀ‖ within tolerance; Cholesky succeeds exactly when A is positive definite.
- **Numerical failure mode:** A matrix that is positive definite in exact arithmetic and fails Cholesky after rounding near the definiteness boundary.
- **Artifact:** Spectra v10 symmetric eigensolver plus a Cholesky definiteness oracle.
- **Branches:** [[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Symmetric Matrices, Spectral Theorem & Quadratic Forms]]

### v11 — Singular Value Decomposition

- **Modules:** SVD from scratch, relation to the eigenvalues of AᵀA and AAᵀ, geometric reading as rotate-scale-rotate, pseudoinverse, numerical rank, the four subspaces from U and V.
- **Theorems:** Existence of the SVD for every real matrix; the singular values are the square roots of the eigenvalues of AᵀA.
- **Invariant:** ‖A − UΣVᵀ‖ within tolerance; U and V orthogonal; singular values non-negative and ordered; cond₂(A) = σ_max / σ_min.
- **Numerical failure mode:** Forming AᵀA explicitly and losing half the digits of the small singular values.
- **Artifact:** Spectra v11 SVD, the single most important technical piece of this atlas.
- **Branches:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]]

### v12 — Low-rank approximation, PCA and compression

- **Modules:** Truncated SVD, Eckart-Young, approximation error against k, data centering, PCA through the SVD, explained variance, image compression.
- **Theorems:** Eckart-Young-Mirsky theorem for the spectral and Frobenius norms.
- **Invariant:** ‖A − A_k‖₂ = σ_{k+1} exactly, so the truncation error is known before truncating; PCA components are orthonormal.
- **Numerical failure mode:** Running PCA on uncentered data and recovering the mean as the first component.
- **Artifact:** Spectra v12 low-rank toolkit with an error-versus-k study on a seeded synthetic image.
- **Branches:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]]

### v13 — High-dimensional geometry lab

- **Modules:** Angle distribution of random vectors against dimension, volume concentration near the shell, distance concentration, nearest-neighbour consequences, Johnson-Lindenstrauss projections.
- **Theorems:** Johnson-Lindenstrauss lemma; concentration of the norm of a random Gaussian vector.
- **Invariant:** Every claim ships with the seeded experiment that measures it and, where reasonable, the theoretical bound it should match.
- **Numerical failure mode:** Nearest-neighbour search becoming meaningless once (max − min)/min collapses toward zero.
- **Artifact:** Spectra v13 measurement lab: no assertion without a reproducible number.
- **Branches:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|High-Dimensional Geometry & the Failure of Intuition]]

### v14 — Embedding and semantic retrieval engine

- **Modules:** Vector store, normalization, cosine and inner-product scoring, exact brute-force search, SVD dimensionality reduction, a random-projection or clustering index, recall@k.
- **Theorems:** Equivalence of cosine and Euclidean ranking on the unit sphere; distortion bounds for random projection.
- **Invariant:** Recall@k is always measured against exact search; on normalized vectors cosine ranking and Euclidean ranking agree, and the proof of that equivalence is required.
- **Numerical failure mode:** An approximate index whose speedup is reported without the recall it cost.
- **Artifact:** Spectra v14 retrieval engine with zero linear-algebra dependencies. This closes the arc that started the atlas.
- **Branches:** [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similarity & Semantic Geometry]]

### v15 — Sparse and large-scale awareness

- **Modules:** CSR and CSC storage, sparse matrix-vector product, Jacobi and Gauss-Seidel, conjugate gradient for the symmetric positive definite case, Krylov subspaces as a concept.
- **Theorems:** Convergence of conjugate gradient in at most n steps in exact arithmetic, and why that guarantee dissolves in floating point.
- **Invariant:** A sparse product agrees with its dense counterpart within tolerance; conjugate gradient decreases the A-norm of the error monotonically.
- **Numerical failure mode:** Fill-in turning a sparse factorization into a dense one and exhausting memory.
- **Artifact:** Spectra v15 sparse module, introductory in scope and explicit about it.
- **Branches:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]]

### v16 — Verification, proof and the bridge forward

- **Modules:** Full property-based suite over every atlas invariant, differential verification against NumPy and LAPACK, pathological-matrix stability tests, an executable invariant registry, a small set of Lean 4 proofs.
- **Theorems:** A selected subset formalized in Lean 4, chosen for pedagogical value rather than difficulty.
- **Invariant:** Every registered invariant has an executing test; every oracle comparison declares its tolerance and its justification.
- **Numerical failure mode:** An invariant that only passes because its tolerance was widened until it did.
- **Artifact:** Spectra v16 verification harness and the bridge document toward Mathematics Atlas II: the derivative as the best linear approximation.
- **Branches:** [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]] · [[linear-algebra/mathematical-language-notation-and-proof/index|Mathematical Language, Notation & Proof]]

## Stack and constraints

- TypeScript as the canonical implementation language.
- Vitest with property-based testing through fast-check.
- Python with NumPy and SciPy **only** as a differential-verification oracle and for fixture generation, always declared as such.
- Lean 4 for a small, selected set of formalized proofs, in the same role TLA+ plays in the Payments Atlas: a demonstration of rigour, not the primary medium.
- React and Vite only for interactive geometric visualizers where they genuinely add something.
- Docker Compose only if a lab requires it.

Zero linear-algebra libraries inside Spectra. Everything runs locally. No paid services. No GPU.

## Verification report format

```text
theorem
statement
proof status (proved / cited / deferred)
implementation
property tests
oracle comparison
condition number range tested
observed error
declared tolerance
failure cases found
```

**Connects to:** [[linear-algebra/start-here|Start Here]] · [[linear-algebra/invariant-registry|Invariant Registry]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]]
