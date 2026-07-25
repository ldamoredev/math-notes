---
title: Singular Value Decomposition & Low-Rank Structure
description: Every linear map is a rotation, a scaling and a rotation. Singular values, numerical rank, the pseudoinverse, Eckart-Young, truncated SVD, PCA, compression, and the link to the four subspaces.
tags: [linear-algebra, spectral, branch-index]
order: 34
updated: 2026-07-24
featured: false
draft: false
---

# Singular Value Decomposition & Low-Rank Structure

## Introduction

Every linear map, of any shape, is a rotation followed by an axis-aligned scaling followed by another rotation. That is the singular value decomposition, and it is the most important technical result in this atlas.

## Why It Matters

The SVD gives numerical rank, the pseudoinverse, the condition number, the best low-rank approximation, principal component analysis, and the four subspaces, all from one factorization. When a black box in a production system is doing something with matrices, it is usually doing this.

## Mental Model

Take the unit sphere. Any linear map sends it to an ellipsoid. The directions of the ellipsoid's axes and their lengths are exactly what the SVD reports, and the input directions that map to those axes are the other half.

## Questions This Branch Answers

- Why does every matrix, including non-square and singular ones, have an SVD?
- What exactly does the Eckart-Young theorem promise about truncation, and in which norms?
- How do the four fundamental subspaces read off U and V?

## Scope

The SVD statement and geometry, the relation to the eigenvalues of A transpose A and A A transpose, singular values and numerical rank, the pseudoinverse and minimum-norm least squares, the four subspaces read from U and V, truncated SVD, the Eckart-Young theorem, principal component analysis, compression, and the condition number as the ratio of extreme singular values.

## Out of Scope

Randomized SVD algorithms beyond a mention, tensor decompositions, and the internals of the Golub-Kahan bidiagonalization, which is named as the real algorithm and not implemented at this stage.

## Dependencies

The spectral theorem for the existence argument, orthogonality for the geometry, and rank and the four subspaces for the structural reading. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `every-matrix-is-a-rotation-a-scaling-and-a-rotation` — The geometric statement first, with the sphere-to-ellipsoid picture built before any formula.
- `the-svd-exists-for-every-matrix` — The existence proof through the spectral theorem applied to A transpose A.
- `singular-values-are-not-eigenvalues` — The relationship, the cases where they coincide, and the cases where confusing them is a bug.
- `numerical-rank-from-singular-values` — The honest rank computation, with the threshold as a required and justified argument.
- `the-pseudoinverse` — Constructed from the SVD, and shown to give the minimum-norm least-squares solution.
- `the-four-subspaces-from-u-and-v` — The complete structural picture, obtained for free once the factorization exists.
- `eckart-young-and-optimal-truncation` — The theorem, its proof sketch, and the exact statement of what norm it optimizes.
- `truncated-svd-and-the-error-you-can-predict` — The error equals the next singular value, so the cost of truncation is known before truncating.
- `pca-through-the-svd` — PCA derived as centered data plus a truncated SVD, with the centering step given its own emphasis.
- `condition-number-from-singular-values` — The definition, and why this is the number that predicts error amplification.

## Spectra Milestone

Spectra v11 and v12. The SVD implemented from scratch, then truncation, Eckart-Young verification, PCA and a compression study with error measured against k.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Every real matrix has a singular value decomposition | `proved` | Proved through the spectral theorem applied to A transpose A, with the rank-deficient case handled explicitly. |
| The singular values are the square roots of the eigenvalues of A transpose A | `proved` | Proved directly, and immediately flagged as a bad way to compute them. |
| Eckart-Young-Mirsky theorem | `proved` | Proved for the spectral norm; the Frobenius case is stated and cited. |
| The pseudoinverse gives the minimum-norm least-squares solution | `proved` | Proved from the SVD, which makes the argument transparent. |
| The 2-norm condition number equals the ratio of largest to smallest singular value | `proved` | Proved from the definition of the induced 2-norm. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- The norm of A minus U Sigma V transpose stays within a declared tolerance.
- U and V are orthogonal within a declared tolerance.
- Singular values are non-negative and returned in non-increasing order.
- Numerical rank equals the count of singular values above the declared threshold, and the threshold is part of the returned result.
- The 2-norm condition number equals sigma max over sigma min within a declared tolerance.

## Numerical Failure Modes

Forming A transpose A explicitly squares the condition number and destroys the small singular values: for a matrix with a condition number of ten to the eighth, the smallest singular values computed this way have no correct digits. The atlas implements the naive route, measures the damage, and then names the bidiagonalization approach that production libraries use.

## Misconceptions Addressed

- "The SVD is just eigendecomposition for non-square matrices." It applies to every matrix including diagonalizable square ones, where it generally differs from the eigendecomposition.
- "Truncating to rank k loses an unpredictable amount." Eckart-Young says the spectral-norm error is exactly the next singular value.
- "PCA and SVD are different techniques." PCA is a truncated SVD of centered data, and the centering is the only difference that matters.

## Primary Sources

- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 4 to 5 and 31 — Primary source for the SVD as the organizing idea of numerical linear algebra.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, chapters 2 and 8 — Primary source for the algorithms and the bidiagonalization approach.
- Carl Eckart and Gale Young, "The approximation of one matrix by another of lower rank", Psychometrika, 1936 — The original low-rank approximation result, cited to the source rather than to a survey.
- Stephen Boyd and Lieven Vandenberghe, *Introduction to Applied Linear Algebra*, Cambridge, 2018 — Used for the applied reading of low-rank structure.

**Connects to:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|High-Dimensional Geometry & the Failure of Intuition]] · [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similarity & Semantic Geometry]] · [[linear-algebra/spectra-roadmap|Spectra]]
