---
title: Invariant Registry
description: Every claim the atlas expects to hold, written so that it can be executed as a property test rather than believed.
tags: [linear-algebra, registry, invariants]
order: 5
updated: 2026-07-24
featured: false
draft: false
---

# Invariant Registry

An invariant here is a claim that Spectra can check. Exact invariants hold over the rational implementation with no qualification. Numerical invariants hold within a declared tolerance, and a numerical invariant without a norm and a tolerance is not an invariant — it is a hope.

The rule that governs this registry: **a tolerance is never widened to make a failing test pass.** A failing invariant is investigated. If the tolerance was wrong, the derivation that produced it was wrong, and the derivation is what gets fixed.

| ID | Invariant | Branch | Spectra |
|---|---|---|---|
| LA-001 | Every symbol used in a note is declared in that note or already present in the notation registry. | Mathematical Language, Notation & Proof | v16 |
| LA-002 | Every theorem statement in the atlas has one of exactly three proof statuses: proved, cited, or deferred. | Mathematical Language, Notation & Proof | v16 |
| LA-003 | A visual argument is never labelled as a proof. | Mathematical Language, Notation & Proof | v16 |
| LA-004 | Field laws hold exactly over the rational implementation and are checked by property tests. | Sets, Functions, Relations & Structure | v0 |
| LA-005 | Floating-point arithmetic satisfies the field laws only approximately, and the atlas records which law fails first and by how much. | Sets, Functions, Relations & Structure | v0 |
| LA-006 | Composition of maps is associative, and the implementation is tested for it rather than assumed. | Sets, Functions, Relations & Structure | v0 |
| LA-007 | Associativity, commutativity, identity and inverse hold exactly over the rational implementation. | Vectors, Vector Spaces & Axioms | v0 |
| LA-008 | Distributivity holds exactly over the rational implementation. | Vectors, Vector Spaces & Axioms | v0 |
| LA-009 | Floating-point addition violates associativity, and the atlas exhibits a concrete triple where it does. | Vectors, Vector Spaces & Axioms | v0 |
| LA-010 | A dimension mismatch is a type-level or explicit runtime error, never a silent broadcast. | Vectors, Vector Spaces & Axioms | v0 |
| LA-011 | Coordinates round-trip exactly over the rational implementation: coordinates then reconstruction returns the original vector. | Span, Independence, Basis & Dimension | v1 |
| LA-012 | A basis of an n-dimensional space has exactly n elements. | Span, Independence, Basis & Dimension | v1 |
| LA-013 | Any n+1 vectors in an n-dimensional space are reported as dependent. | Span, Independence, Basis & Dimension | v1 |
| LA-014 | A change-of-basis matrix is invertible, and its inverse is the change of basis in the other direction. | Span, Independence, Basis & Dimension | v1 |
| LA-015 | Converting a vector to coordinates and back returns the original exactly over the rationals. | Coordinates, Change of Basis & Similarity | v1 |
| LA-016 | The change-of-basis matrix from B to C is the inverse of the one from C to B. | Coordinates, Change of Basis & Similarity | v1 |
| LA-017 | The same map represented in two bases produces similar matrices, verified numerically within a declared tolerance. | Coordinates, Change of Basis & Similarity | v1 |
| LA-018 | Any matrix without a declared basis is rejected by the representation layer. | Coordinates, Change of Basis & Similarity | v1 |
| LA-019 | T(ax + by) equals aT(x) + bT(y) for randomly generated scalars and vectors, exactly over the rationals and within tolerance over floats. | Linear Maps & Their Matrices | v2 |
| LA-020 | The matrix built from the action on a basis reproduces the map on every test vector. | Linear Maps & Their Matrices | v2 |
| LA-021 | A map is rejected as non-linear when the property test finds a counterexample, and the counterexample is reported. | Linear Maps & Their Matrices | v2 |
| LA-022 | matrix(T composed with S) equals matrix(T) times matrix(S), exactly over the rationals. | Matrix Algebra, Composition & Inverses | v2 |
| LA-023 | Matrix multiplication is associative to within a declared tolerance over floats, and the drift is reported. | Matrix Algebra, Composition & Inverses | v2 |
| LA-024 | A times its inverse equals the identity within a tolerance justified by the condition number, never by exact equality. | Matrix Algebra, Composition & Inverses | v2 |
| LA-025 | The same map in two bases yields similar matrices. | Matrix Algebra, Composition & Inverses | v2 |
| LA-026 | PA equals LU within a declared tolerance, with the norm stated. | Linear Systems, Elimination & Factorization | v3, v15 |
| LA-027 | The residual of a computed solution is reported and never assumed to be zero. | Linear Systems, Elimination & Factorization | v3, v15 |
| LA-028 | The multipliers produced by partial pivoting are bounded by one in absolute value. | Linear Systems, Elimination & Factorization | v3, v15 |
| LA-029 | An inconsistent system is reported as inconsistent rather than returned as a least-squares answer without saying so. | Linear Systems, Elimination & Factorization | v3, v15 |
| LA-030 | rank plus nullity equals the number of columns. | Rank, Nullspace & the Four Subspaces | v4 |
| LA-031 | Every nullspace basis vector satisfies Ax = 0 within a declared tolerance. | Rank, Nullspace & the Four Subspaces | v4 |
| LA-032 | Row space vectors are orthogonal to nullspace vectors within a declared tolerance. | Rank, Nullspace & the Four Subspaces | v4 |
| LA-033 | Numerical rank is reported together with the tolerance that produced it, and changing the tolerance changes the reported rank. | Rank, Nullspace & the Four Subspaces | v4 |
| LA-034 | det(AB) equals det(A) times det(B) within a declared tolerance. | Determinants, Volume & Orientation | v5 |
| LA-035 | det(A transpose) equals det(A) within a declared tolerance. | Determinants, Volume & Orientation | v5 |
| LA-036 | Swapping two rows flips the sign exactly. | Determinants, Volume & Orientation | v5 |
| LA-037 | det(A) is zero exactly when A is singular in exact arithmetic, and the atlas never uses a computed determinant as a singularity test. | Determinants, Volume & Orientation | v5 |
| LA-038 | Cauchy-Schwarz holds for all generated pairs, within a declared tolerance over floats. | Inner Products, Norms & Orthogonality | v6 |
| LA-039 | The triangle inequality holds for all generated pairs, within a declared tolerance. | Inner Products, Norms & Orthogonality | v6 |
| LA-040 | Orthogonal matrices preserve the 2-norm within a tolerance justified by machine epsilon. | Inner Products, Norms & Orthogonality | v6 |
| LA-041 | The measured value of the norm of Q transpose Q minus the identity stays below a declared, algorithm-dependent tolerance, and the two Gram-Schmidt variants declare different tolerances. | Inner Products, Norms & Orthogonality | v6 |
| LA-042 | P squared equals P within a declared tolerance. | Projections, Least Squares & QR | v7 |
| LA-043 | P equals P transpose within a declared tolerance. | Projections, Least Squares & QR | v7 |
| LA-044 | The residual is orthogonal to the column space within a declared tolerance. | Projections, Least Squares & QR | v7 |
| LA-045 | On an ill-conditioned input, the QR route produces a smaller forward error than the normal equations, and the experiment reports both. | Projections, Least Squares & QR | v7 |
| LA-046 | The norm of Av minus lambda v stays within a declared tolerance for every computed pair. | Eigenvalues, Eigenvectors & Diagonalization | v9 |
| LA-047 | The trace equals the sum of computed eigenvalues within a declared tolerance. | Eigenvalues, Eigenvectors & Diagonalization | v9 |
| LA-048 | The determinant equals the product of computed eigenvalues within a declared tolerance. | Eigenvalues, Eigenvectors & Diagonalization | v9 |
| LA-049 | Similar matrices produce the same eigenvalues within a declared tolerance. | Eigenvalues, Eigenvectors & Diagonalization | v9 |
| LA-050 | A symmetric matrix produces eigenvalues with zero imaginary part to within a declared tolerance. | Symmetric Matrices, Spectral Theorem & Quadratic Forms | v10 |
| LA-051 | The norm of A minus Q Lambda Q transpose stays within a declared tolerance. | Symmetric Matrices, Spectral Theorem & Quadratic Forms | v10 |
| LA-052 | The norm of Q transpose Q minus the identity stays within a declared tolerance. | Symmetric Matrices, Spectral Theorem & Quadratic Forms | v10 |
| LA-053 | Cholesky succeeds exactly on the inputs classified as positive definite, and the boundary cases are reported rather than hidden. | Symmetric Matrices, Spectral Theorem & Quadratic Forms | v10 |
| LA-054 | The norm of A minus U Sigma V transpose stays within a declared tolerance. | Singular Value Decomposition & Low-Rank Structure | v11, v12 |
| LA-055 | U and V are orthogonal within a declared tolerance. | Singular Value Decomposition & Low-Rank Structure | v11, v12 |
| LA-056 | Singular values are non-negative and returned in non-increasing order. | Singular Value Decomposition & Low-Rank Structure | v11, v12 |
| LA-057 | Numerical rank equals the count of singular values above the declared threshold, and the threshold is part of the returned result. | Singular Value Decomposition & Low-Rank Structure | v11, v12 |
| LA-058 | The 2-norm condition number equals sigma max over sigma min within a declared tolerance. | Singular Value Decomposition & Low-Rank Structure | v11, v12 |
| LA-059 | Every claim in this branch is accompanied by a seeded experiment and its measured output. | High-Dimensional Geometry & the Failure of Intuition | v13 |
| LA-060 | Reported measurements include the seed, the dimension range, the sample size and the estimator used. | High-Dimensional Geometry & the Failure of Intuition | v13 |
| LA-061 | Measured distortion under random projection stays inside the Johnson-Lindenstrauss bound for the stated failure probability. | High-Dimensional Geometry & the Failure of Intuition | v13 |
| LA-062 | Recall at k is always measured against exact brute-force search on the same data and seed. | Embeddings, Similarity & Semantic Geometry | v14 |
| LA-063 | Normalized vectors have unit norm within a declared tolerance, and the tolerance is stated. | Embeddings, Similarity & Semantic Geometry | v14 |
| LA-064 | Cosine ranking and Euclidean ranking agree on normalized vectors, verified as a property test. | Embeddings, Similarity & Semantic Geometry | v14 |
| LA-065 | Any reported speedup is accompanied by the recall it cost. | Embeddings, Similarity & Semantic Geometry | v14 |
| LA-066 | No test compares floating-point values for exact equality. | Numerical Linear Algebra, Stability & Verification | v8, v15, v16 |
| LA-067 | Every numerical comparison declares a tolerance, the norm used, and a justification in terms of machine epsilon and the condition number. | Numerical Linear Algebra, Stability & Verification | v8, v15, v16 |
| LA-068 | Every reported error is accompanied by the condition number of the input that produced it. | Numerical Linear Algebra, Stability & Verification | v8, v15, v16 |
| LA-069 | Every experiment is reproducible from a stated seed. | Numerical Linear Algebra, Stability & Verification | v8, v15, v16 |
| LA-070 | A tolerance is never widened to make a failing test pass; a failing invariant is investigated. | Numerical Linear Algebra, Stability & Verification | v8, v15, v16 |

## Numerical failure modes by branch

- **Mathematical Language, Notation & Proof** — None yet: this branch is pre-numerical. Its contribution to numerical work is the habit of stating hypotheses, which is exactly what a tolerance declaration is.
- **Sets, Functions, Relations & Structure** — Floating point is not a field. Addition is not associative, multiplication does not distribute exactly over addition, and there is no exact multiplicative inverse for most elements. This branch is where that fact is first measured rather than merely stated.
- **Vectors, Vector Spaces & Axioms** — Floating-point addition is not associative, so `(a+b)+c` and `a+(b+c)` can differ. Cancellation between nearly equal magnitudes destroys significant digits. Both are demonstrated at v0 with concrete values rather than described in the abstract.
- **Span, Independence, Basis & Dimension** — Independence testing in floating point is a rank decision in disguise. Nearly dependent vectors are reported as independent when the pivot threshold is too small and as dependent when it is too large, and neither answer is wrong without a declared tolerance.
- **Coordinates, Change of Basis & Similarity** — Composing many changes of basis multiplies conditioning. A poorly conditioned basis amplifies error at every round-trip, and the atlas measures the drift over repeated conversions rather than assuming it away.
- **Linear Maps & Their Matrices** — Verifying linearity numerically is a tolerance decision. A map that is linear in exact arithmetic will fail an exact equality test in floating point, so the property test declares a norm and a tolerance and justifies both.
- **Matrix Algebra, Composition & Inverses** — Floating-point matrix multiplication is not associative, and the discrepancy grows with the condition number and the dimension. Inverting a matrix and multiplying is measurably worse than solving, and Spectra measures both.
- **Linear Systems, Elimination & Factorization** — Small pivots amplify error catastrophically. The Hilbert matrix produces a computed solution that is entirely wrong while its residual looks small, which is the canonical demonstration that a small residual is not evidence of a correct answer.
- **Rank, Nullspace & the Four Subspaces** — Rank computed with exact zero tests on floating-point pivots is meaningless. A nearly rank-deficient matrix reports full rank, and the resulting solution is dominated by noise. Rank determined through singular values with a stated threshold is the honest version.
- **Determinants, Volume & Orientation** — Determinants overflow and underflow long before the matrix is numerically interesting: for a well-conditioned matrix of size one hundred with entries near ten, the determinant leaves double range. Scaling A by one tenth divides the determinant by ten to the n and leaves the condition number unchanged.
- **Inner Products, Norms & Orthogonality** — Classical Gram-Schmidt loses orthogonality proportionally to the square of the condition number; modified Gram-Schmidt loses it proportionally to the condition number itself. Both are measured on the same input at Spectra v6 rather than compared by reputation.
- **Projections, Least Squares & QR** — Forming A transpose A squares the condition number, which halves the number of correct digits. On a matrix with a condition number of ten to the eighth, the normal equations return a solution with no correct digits while QR still returns roughly eight.
- **Eigenvalues, Eigenvectors & Diagonalization** — Eigenvalues of non-symmetric matrices can be extremely sensitive to perturbations: a change in the last bit of one entry can move an eigenvalue by an amount governed by the eigenvector condition number. Nearly defective matrices are the worst case, and Spectra exhibits one.
- **Symmetric Matrices, Spectral Theorem & Quadratic Forms** — Definiteness is a boundary condition and floating point sits on boundaries badly. A matrix that is positive definite by a margin smaller than the rounding error can fail Cholesky, and a semi-definite matrix can appear indefinite with a tiny negative eigenvalue. Both are demonstrated with seeded examples.
- **Singular Value Decomposition & Low-Rank Structure** — Forming A transpose A explicitly squares the condition number and destroys the small singular values: for a matrix with a condition number of ten to the eighth, the smallest singular values computed this way have no correct digits. The atlas implements the naive route, measures the damage, and then names the bidiagonalization approach that production libraries use.
- **High-Dimensional Geometry & the Failure of Intuition** — Distance computations in high dimension accumulate error over the sum of squares, and cancellation matters when comparing nearly equal distances. Since distances concentrate, the comparisons that matter are exactly the ones between nearly equal quantities, which is the worst case for floating point.
- **Embeddings, Similarity & Semantic Geometry** — Cosine similarity between nearly identical vectors is a difference of nearly equal quantities and loses precision exactly where the ranking is tightest. Normalizing a vector whose norm is near the underflow threshold produces garbage. Both cases get explicit handling and an explicit test.
- **Numerical Linear Algebra, Stability & Verification** — This branch is the catalogue: cancellation, overflow and underflow, loss of orthogonality, squared conditioning from the normal equations and from forming A transpose A, rank misdetection from an unstated threshold, sensitivity of eigenvalues near defectiveness, and definiteness decided on the wrong side of the rounding boundary.

**Connects to:** [[linear-algebra/theorem-registry|Theorem Registry]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]] · [[linear-algebra/spectra-roadmap|Spectra]]
