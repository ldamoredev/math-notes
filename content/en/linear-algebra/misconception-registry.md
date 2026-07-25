---
title: Misconception Registry
description: The beliefs this atlas exists to dismantle, gathered in one place with the branch that does the dismantling.
tags: [linear-algebra, registry, misconceptions]
order: 6
updated: 2026-07-24
featured: false
draft: false
---

# Misconception Registry

Most of what makes linear algebra feel arbitrary is a small number of load-bearing misconceptions, usually installed by a course that taught technique without meaning. This registry names them. Three of them carry the whole atlas:

1. **A vector is a list of numbers.** It is an element of a space; the list is a representation in a chosen basis.
2. **A matrix is a table of numbers.** It is the representation of a linear map in a chosen basis, and without a declared basis it means nothing.
3. **Exact identities survive floating point.** They do not. They become measurements with a norm and a tolerance.

## Mathematical Language, Notation & Proof

- "A proof is a formality you can skip and still understand the result." The proof is usually where the understanding is.
- "If it is obvious from the picture, it is proved." A picture in two dimensions is evidence about two dimensions and nothing else.
- "Lemma means unimportant." A lemma is a result stated for reuse; some of the most important results in this atlas are lemmas.

[[linear-algebra/mathematical-language-notation-and-proof/index|Mathematical Language, Notation & Proof]]

## Sets, Functions, Relations & Structure

- "A function is its formula." Two functions with the same formula and different codomains are different functions, and surjectivity depends on the codomain.
- "`double` is a field, near enough." It is not, and the atlas measures the gap instead of waving at it.
- "Bijective means invertible in code." Invertible as a mathematical function says nothing about numerical invertibility.

[[linear-algebra/sets-functions-relations-and-structure/index|Sets, Functions, Relations & Structure]]

## Vectors, Vector Spaces & Axioms

- "A vector is a list of numbers." The list is a representation in a chosen basis; the vector is the element.
- "A vector is an arrow with magnitude and direction." True in the plane, useless for a space of polynomials, and the axioms cover both.
- "The axioms are arbitrary bookkeeping." Removing any one of them breaks a specific theorem, and the atlas shows which.

[[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectors, Vector Spaces & Axioms]]

## Span, Independence, Basis & Dimension

- "Independence means no vector is a multiple of another." That is pairwise independence, which is strictly weaker.
- "The standard basis is the real one and others are transformations of it." No basis is distinguished by the axioms.
- "Testing independence is exact." It is exact over the rationals and a tolerance decision over floats.

[[linear-algebra/span-independence-basis-and-dimension/index|Span, Independence, Basis & Dimension]]

## Coordinates, Change of Basis & Similarity

- "The coordinates are the vector." They are a description relative to a choice.
- "Change of basis is just multiplying by some matrix." It is a specific matrix determined by two bases, and getting its direction backwards is the most common error in the subject.
- "Similar matrices are equal after simplification." They represent the same map and are generally not equal.

[[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordinates, Change of Basis & Similarity]]

## Linear Maps & Their Matrices

- "A matrix is a two-dimensional array." An array is a storage layout; a matrix is a representation of a map in a basis.
- "Linear means the graph is a straight line." `f(x) = x + 1` has a straight graph and is not linear.
- "The columns of a matrix are just the data." They are the images of the basis vectors, and knowing that makes matrix multiplication derivable.

[[linear-algebra/linear-maps-and-their-matrices/index|Linear Maps & Their Matrices]]

## Matrix Algebra, Composition & Inverses

- "Matrix multiplication is row times column because that is the definition." It is that way because composition forces it.
- "A inverse times b is how you solve Ax = b." It is how you get a worse answer more slowly.
- "Transpose just flips the matrix." It flips the indices, but it means the adjoint, and that meaning is what survives a change of basis.

[[linear-algebra/matrix-algebra-composition-and-inverses/index|Matrix Algebra, Composition & Inverses]]

## Linear Systems, Elimination & Factorization

- "A small residual means an accurate solution." It means backward stability, and forward error also depends on conditioning.
- "Pivoting is only needed when a pivot is zero." A pivot that is merely small is enough to lose most of the available digits.
- "Elimination is exact because the operations are simple." Each operation rounds, and the roundings accumulate.

[[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]]

## Rank, Nullspace & the Four Subspaces

- "Rank is the number of non-zero rows after elimination." That is a procedure, and in floating point the procedure needs a threshold.
- "Full rank means well conditioned." A matrix can have full rank and a condition number of ten to the twelfth.
- "The nullspace is just the zero vector for most matrices." For any matrix with more columns than rows it is not, and that case is the common one in data work.

[[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]]

## Determinants, Volume & Orientation

- "The determinant measures how invertible a matrix is." It does not. The condition number does.
- "Cofactor expansion is how determinants are computed." It is how they are defined in many courses and how they are computed almost nowhere.
- "A tiny determinant means a near-singular matrix." Not without knowing the scale of the entries.

[[linear-algebra/determinants-volume-and-orientation/index|Determinants, Volume & Orientation]]

## Inner Products, Norms & Orthogonality

- "Cosine similarity and Euclidean distance are different metrics with different meanings." On normalized vectors they induce the same ranking, and the atlas proves it.
- "Normalizing is a preprocessing detail." It changes which geometry you are working in.
- "Gram-Schmidt is Gram-Schmidt." The classical and modified variants produce measurably different orthogonality on the same input.

[[linear-algebra/inner-products-norms-and-orthogonality/index|Inner Products, Norms & Orthogonality]]

## Projections, Least Squares & QR

- "Projection and normalization are the same kind of operation." Projection changes which subspace you are in; normalization changes only length.
- "The normal equations are the definition of least squares." They are one characterization, and the worst one to compute with.
- "Least squares needs statistics to make sense." It needs an inner product. The statistics is a separate, later layer.

[[linear-algebra/projections-least-squares-and-qr/index|Projections, Least Squares & QR]]

## Eigenvalues, Eigenvectors & Diagonalization

- "Eigenvalues and singular values are two names for the same thing." They coincide only for symmetric positive semi-definite matrices, and the atlas keeps them apart everywhere else.
- "Every matrix can be diagonalized." Defective matrices exist and are not exotic.
- "Complex eigenvalues mean something went wrong." They mean the map rotates, which is a perfectly ordinary thing for a map to do.

[[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Eigenvalues, Eigenvectors & Diagonalization]]

## Symmetric Matrices, Spectral Theorem & Quadratic Forms

- "Symmetric means positive definite." Symmetry gives real eigenvalues; definiteness additionally requires them to be positive.
- "A tiny negative eigenvalue means the matrix is indefinite." On a semi-definite matrix it usually means rounding, and distinguishing the cases needs a declared tolerance.
- "The spectral theorem is a special case that rarely applies." Covariance, Gram, Hessian and Laplacian matrices are all symmetric.

[[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Symmetric Matrices, Spectral Theorem & Quadratic Forms]]

## Singular Value Decomposition & Low-Rank Structure

- "The SVD is just eigendecomposition for non-square matrices." It applies to every matrix including diagonalizable square ones, where it generally differs from the eigendecomposition.
- "Truncating to rank k loses an unpredictable amount." Eckart-Young says the spectral-norm error is exactly the next singular value.
- "PCA and SVD are different techniques." PCA is a truncated SVD of centered data, and the centering is the only difference that matters.

[[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]]

## High-Dimensional Geometry & the Failure of Intuition

- "High dimension is like three dimensions with more room." It is not; the volume moves to the surface and the distances converge.
- "The curse of dimensionality means everything gets slower." It is a statement about geometry, not about running time, and the running time consequences follow from the geometry.
- "Johnson-Lindenstrauss lets you compress to any dimension you like." The target dimension depends on the number of points and the distortion you accept, and the lemma says nothing about preserving structure other than pairwise distances.

[[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|High-Dimensional Geometry & the Failure of Intuition]]

## Embeddings, Similarity & Semantic Geometry

- "The geometry discovers meaning." Training put the structure there; linear algebra is the language in which it can be expressed and measured.
- "Vector arithmetic on concepts works reliably." It works sometimes, under conditions, and the atlas states the conditions rather than repeating the famous example.
- "Cosine similarity is a different metric from Euclidean distance." On normalized vectors they rank identically, and the proof is three lines.
- "Reducing dimensions is free if the error is small." A small reconstruction error can still reorder the top results, and only a recall measurement settles it.

[[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similarity & Semantic Geometry]]

## Numerical Linear Algebra, Stability & Verification

- "Double precision is enough, so this does not apply to me." Sixteen digits and a condition number of ten to the twelfth leaves four.
- "A small residual means an accurate answer." It means backward stability; forward error also needs the condition number.
- "The library is correct, so my result is correct." A backward-stable library solves a nearby problem exactly, and how near is your responsibility to know.
- "Tolerances are arbitrary anyway." A tolerance derived from machine epsilon and conditioning is not arbitrary, and one tuned until the test passes is not a tolerance.

[[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]]

**Connects to:** [[linear-algebra/must-know|Must Know]] · [[linear-algebra/theorem-registry|Theorem Registry]]
