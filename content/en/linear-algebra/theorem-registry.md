---
title: Theorem Registry
description: Every theorem the atlas states, with an explicit proof status: proved here, cited to a primary source, or deliberately deferred.
tags: [linear-algebra, registry, theorems]
order: 4
updated: 2026-07-24
featured: false
draft: false
---

# Theorem Registry

A theorem without a proof status is not a theorem in this atlas. This registry is generated from the branch indexes, so it cannot drift away from them. Three statuses exist and no others:

- `proved` — the proof is written out in the atlas, with every hypothesis named and the strategy explained.
- `cited` — the result is used with an exact primary-source reference: author, work, edition, chapter.
- `deferred` — the proof is genuinely beyond the level at which the result first appears. The atlas says so, names the source, and never pretends the result was established here.

**Total:** 79 — `cited` 9 · `deferred` 1 · `proved` 69

## Mathematical Language, Notation & Proof

| Statement | Status | Note |
|---|---|---|
| Negation of a quantified statement | `proved` | The negation of `for all x, P(x)` is `there exists x with not P(x)`, and symmetrically. Proved directly from the definitions. |
| Principle of mathematical induction | `cited` | Taken as a property of the natural numbers, cited to a primary source rather than derived, because deriving it needs an axiomatization that belongs elsewhere. |
| Contrapositive equivalence | `proved` | `P implies Q` and `not Q implies not P` have the same truth table, proved exhaustively. |

[[linear-algebra/mathematical-language-notation-and-proof/index|Mathematical Language, Notation & Proof]]

## Sets, Functions, Relations & Structure

| Statement | Status | Note |
|---|---|---|
| A function has a two-sided inverse if and only if it is a bijection | `proved` | Both directions proved directly; this is the template for the invertibility results that follow. |
| The composition of injections is an injection, and of surjections a surjection | `proved` | Short direct proofs used as first exercises in the atlas's proof discipline. |
| An equivalence relation on a set induces a partition, and conversely | `proved` | Proved in both directions; the machinery reappears for similarity classes. |
| Every field has no zero divisors | `proved` | Direct from the existence of multiplicative inverses; explains why elimination can divide by a pivot. |

[[linear-algebra/sets-functions-relations-and-structure/index|Sets, Functions, Relations & Structure]]

## Vectors, Vector Spaces & Axioms

| Statement | Status | Note |
|---|---|---|
| The zero vector is unique | `proved` | A short uniqueness proof, used as the atlas's first worked example of that technique. |
| The additive inverse of a vector is unique | `proved` | Same technique, immediately reused so the pattern registers. |
| The scalar zero times any vector is the zero vector | `proved` | A result that looks like notation but is not: it must be derived, and the derivation shows the axioms doing work. |
| A non-empty subset closed under addition and scalar multiplication is a subspace | `proved` | The subspace test, proved and then used constantly. |

[[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectors, Vector Spaces & Axioms]]

## Span, Independence, Basis & Dimension

| Statement | Status | Note |
|---|---|---|
| Steinitz exchange lemma | `proved` | Proved in full; it is the machinery that makes the dimension theorem work. |
| Every basis of a finite-dimensional space has the same number of elements | `proved` | Proved from the exchange lemma. This is the theorem that makes dimension well defined. |
| Any n+1 vectors in an n-dimensional space are dependent | `proved` | An immediate corollary, and the first result the property tests exercise. |
| Coordinates relative to a basis are unique | `proved` | Uniqueness proof; without it, coordinate vectors are not well defined. |
| Every spanning set contains a basis, and every independent set extends to one | `proved` | Both constructive, and both implemented at v1. |

[[linear-algebra/span-independence-basis-and-dimension/index|Span, Independence, Basis & Dimension]]

## Coordinates, Change of Basis & Similarity

| Statement | Status | Note |
|---|---|---|
| A change-of-basis matrix is invertible | `proved` | Proved from the fact that both bases span the space. |
| Similarity is an equivalence relation | `proved` | Reflexive, symmetric and transitive, proved directly. |
| Similar matrices have the same trace, determinant, rank and characteristic polynomial | `proved` | Each proved separately; together they define what it means to be a property of the map. |

[[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordinates, Change of Basis & Similarity]]

## Linear Maps & Their Matrices

| Statement | Status | Note |
|---|---|---|
| A linear map is determined by its values on a basis | `proved` | Existence and uniqueness both proved; this is what makes a matrix representation possible at all. |
| The kernel and the image are subspaces | `proved` | Two applications of the subspace test. |
| A linear map is injective if and only if its kernel is trivial | `proved` | Proved in both directions and used constantly afterwards. |
| A linear map between spaces of the same finite dimension is injective if and only if it is surjective | `proved` | A finite-dimensional result with no infinite-dimensional analogue, and the atlas says so. |

[[linear-algebra/linear-maps-and-their-matrices/index|Linear Maps & Their Matrices]]

## Matrix Algebra, Composition & Inverses

| Statement | Status | Note |
|---|---|---|
| The matrix of a composition is the product of the matrices | `proved` | Derived rather than asserted; this derivation is the point of the branch. |
| Matrix multiplication is associative | `proved` | Proved through composition of functions, which makes it a one-line argument instead of an index calculation. |
| A square matrix has a two-sided inverse if and only if it is invertible as a map | `proved` | Connects the matrix statement back to the bijection result. |
| The transpose satisfies the inner-product adjoint property | `proved` | Stated and proved for the real case; the complex conjugate case is noted. |
| (AB) transpose equals B transpose times A transpose | `proved` | Proved from the adjoint property rather than by index manipulation. |

[[linear-algebra/matrix-algebra-composition-and-inverses/index|Matrix Algebra, Composition & Inverses]]

## Linear Systems, Elimination & Factorization

| Statement | Status | Note |
|---|---|---|
| Row operations preserve the solution set | `proved` | Proved by exhibiting the inverse of each elementary operation. |
| Every matrix has a PLU factorization with partial pivoting | `proved` | Constructive proof, which is simultaneously the algorithm. |
| Reduced row echelon form is unique | `proved` | Proved because uniqueness is what allows rank to be read off the form. |
| Triangular solves are backward stable | `cited` | Cited to Higham; the full analysis is beyond the level at which it first appears and the atlas says so. |

[[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]]

## Rank, Nullspace & the Four Subspaces

| Statement | Status | Note |
|---|---|---|
| Rank-nullity theorem | `proved` | Proved by extending a basis of the kernel to a basis of the domain. |
| Row rank equals column rank | `proved` | Proved directly; the result is not obvious and the atlas does not pretend it is. |
| The row space is the orthogonal complement of the nullspace | `proved` | Proved once inner products are available, and used to characterize the minimum-norm solution. |
| The column space is the orthogonal complement of the left nullspace | `proved` | Same argument applied to the transpose. |
| Ax = b is solvable exactly when b lies in the column space | `proved` | A restatement that turns solvability into a subspace membership question. |

[[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]]

## Determinants, Volume & Orientation

| Statement | Status | Note |
|---|---|---|
| There is exactly one alternating multilinear normalized function on the columns | `proved` | The uniqueness proof is what turns the geometric definition into a computable object. |
| det(AB) equals det(A) times det(B) | `proved` | Proved from the axiomatic characterization, which makes the argument short. |
| det(A transpose) equals det(A) | `proved` | Proved through the LU factorization, which also explains why it is not obvious from the volume picture. |
| A is invertible if and only if its determinant is non-zero | `proved` | Proved in both directions and immediately qualified: non-zero is not the same as numerically safe. |

[[linear-algebra/determinants-volume-and-orientation/index|Determinants, Volume & Orientation]]

## Inner Products, Norms & Orthogonality

| Statement | Status | Note |
|---|---|---|
| Cauchy-Schwarz inequality | `proved` | Proved by the standard quadratic argument, with the equality case characterized. |
| The triangle inequality | `proved` | Derived from Cauchy-Schwarz. |
| Pythagoras for orthogonal vectors | `proved` | A three-line proof that makes the geometry of projection immediate. |
| Orthogonal matrices preserve the 2-norm | `proved` | Proved from the adjoint property of the transpose. |
| Every finite-dimensional inner product space has an orthonormal basis | `proved` | Proved constructively by Gram-Schmidt, which is why the proof is also the algorithm. |

[[linear-algebra/inner-products-norms-and-orthogonality/index|Inner Products, Norms & Orthogonality]]

## Projections, Least Squares & QR

| Statement | Status | Note |
|---|---|---|
| The orthogonal projection onto a subspace exists and is unique | `proved` | Existence by construction from an orthonormal basis, uniqueness by the orthogonality characterization. |
| The projection matrix satisfies P squared equals P and P equals P transpose | `proved` | Both proved directly from the construction. |
| The least-squares solution satisfies the normal equations | `proved` | Derived from orthogonality of the residual to the column space. |
| Every matrix has a QR factorization | `proved` | Constructive proof through Householder reflections. |
| Householder QR is backward stable | `cited` | Cited to Higham and Trefethen; the full analysis is deferred and the deferral is stated. |

[[linear-algebra/projections-least-squares-and-qr/index|Projections, Least Squares & QR]]

## Eigenvalues, Eigenvectors & Diagonalization

| Statement | Status | Note |
|---|---|---|
| Every linear operator on a non-zero finite-dimensional complex vector space has an eigenvalue | `proved` | Proved by Axler's polynomial argument, which avoids determinants entirely. |
| Eigenvectors for distinct eigenvalues are linearly independent | `proved` | Proved by induction; it is the reason distinct eigenvalues guarantee diagonalizability. |
| Geometric multiplicity is at most algebraic multiplicity | `proved` | Proved directly, and the strict case exhibited with a defective matrix. |
| Similar matrices have the same eigenvalues | `proved` | Immediate from the definition of similarity, and the reason eigenvalues describe the map. |
| The trace is the sum of the eigenvalues and the determinant is their product | `proved` | Both proved from the characteristic polynomial, with multiplicity counted correctly. |
| Convergence of the unshifted QR algorithm | `deferred` | Genuinely beyond the level at which the algorithm first appears. Cited to Trefethen and Bau, and explicitly not proved here. |

[[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Eigenvalues, Eigenvectors & Diagonalization]]

## Symmetric Matrices, Spectral Theorem & Quadratic Forms

| Statement | Status | Note |
|---|---|---|
| A real symmetric matrix has only real eigenvalues | `proved` | Short proof through the complex inner product, included in full. |
| Spectral theorem for real symmetric matrices | `proved` | Every real symmetric matrix is orthogonally diagonalizable. Proved, with each hypothesis exercised. |
| Eigenvectors of a symmetric matrix for distinct eigenvalues are orthogonal | `proved` | A three-line proof that carries most of the intuition for the theorem. |
| A symmetric matrix is positive definite if and only if all its eigenvalues are positive | `proved` | Proved in both directions through the spectral decomposition. |
| Cholesky factorization exists if and only if the matrix is positive definite | `proved` | Constructive proof; the algorithm and the theorem are the same object. |
| Sylvester's criterion | `cited` | Cited to Horn and Johnson; the proof is longer than its pedagogical value at this point and the atlas says so. |

[[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Symmetric Matrices, Spectral Theorem & Quadratic Forms]]

## Singular Value Decomposition & Low-Rank Structure

| Statement | Status | Note |
|---|---|---|
| Every real matrix has a singular value decomposition | `proved` | Proved through the spectral theorem applied to A transpose A, with the rank-deficient case handled explicitly. |
| The singular values are the square roots of the eigenvalues of A transpose A | `proved` | Proved directly, and immediately flagged as a bad way to compute them. |
| Eckart-Young-Mirsky theorem | `proved` | Proved for the spectral norm; the Frobenius case is stated and cited. |
| The pseudoinverse gives the minimum-norm least-squares solution | `proved` | Proved from the SVD, which makes the argument transparent. |
| The 2-norm condition number equals the ratio of largest to smallest singular value | `proved` | Proved from the definition of the induced 2-norm. |

[[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]]

## High-Dimensional Geometry & the Failure of Intuition

| Statement | Status | Note |
|---|---|---|
| Johnson-Lindenstrauss lemma | `cited` | Stated exactly, with the target dimension and the failure probability made explicit. The full proof needs concentration inequalities from Mathematics Atlas III and is deferred with that reason given. |
| The expected squared norm of a random Gaussian vector grows linearly with dimension | `proved` | A short computation, included because it is the seed of every concentration statement here. |
| Random projection preserves inner products in expectation | `proved` | Proved directly; the variance statement is cited. |
| The fraction of a ball's volume within a shell of relative width epsilon tends to one | `proved` | A one-line computation with a strikingly non-intuitive consequence. |

[[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|High-Dimensional Geometry & the Failure of Intuition]]

## Embeddings, Similarity & Semantic Geometry

| Statement | Status | Note |
|---|---|---|
| On unit vectors, cosine similarity and Euclidean distance induce the same ranking | `proved` | A two-line proof, and the reason normalization is a modelling decision rather than a formatting step. |
| The best rank-k approximation of an embedding matrix is its truncated SVD | `proved` | Eckart-Young applied here; the retrieval-quality consequence is measured, not derived. |
| Random projection preserves pairwise distances within a stated distortion | `cited` | Johnson-Lindenstrauss carried over from the previous branch with the same deferral. |

[[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similarity & Semantic Geometry]]

## Numerical Linear Algebra, Stability & Verification

| Statement | Status | Note |
|---|---|---|
| The condition number bounds the relative forward error in terms of the relative backward error | `proved` | Proved for the linear system case; this inequality is the reason conditioning is the number that matters. |
| Triangular substitution is backward stable | `cited` | Cited to Higham, chapter 8. The full analysis is long and the atlas does not pretend to have given it. |
| Householder QR is backward stable | `cited` | Cited to Higham, chapter 19, with the constant stated. |
| Classical Gram-Schmidt loses orthogonality proportionally to the square of the condition number | `cited` | Cited, and independently measured at Spectra v6 so the reader sees the bound and the measurement together. |

[[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]]

**Connects to:** [[linear-algebra/invariant-registry|Invariant Registry]] · [[linear-algebra/notation-registry|Notation Registry]] · [[linear-algebra/spectra-roadmap|Spectra]]
