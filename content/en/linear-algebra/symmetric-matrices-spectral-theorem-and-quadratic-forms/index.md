---
title: Symmetric Matrices, Spectral Theorem & Quadratic Forms
description: Why symmetry forces real eigenvalues and an orthogonal eigenbasis, quadratic forms as ellipsoids, definiteness and its criteria, Cholesky, the Rayleigh quotient, and covariance as a geometric object.
tags: [linear-algebra, spectral, branch-index]
order: 33
updated: 2026-07-24
featured: false
draft: false
---

# Symmetric Matrices, Spectral Theorem & Quadratic Forms

## Introduction

Symmetric matrices are the well-behaved case: their eigenvalues are always real, their eigenvectors can always be chosen orthonormal, and they are always diagonalizable. The spectral theorem is the statement of that, and it is the most useful theorem in the subject.

## Why It Matters

Covariance matrices, Gram matrices, Hessians and graph Laplacians are symmetric. Every one of them decomposes into orthogonal directions with real scale factors, which is what makes principal component analysis, the SVD and second-order optimization possible.

## Mental Model

A symmetric matrix stretches space along a set of mutually perpendicular axes. Find those axes and the matrix becomes a diagonal list of stretch factors. The quadratic form it defines is an ellipsoid whose principal axes are exactly those directions.

## Questions This Branch Answers

- Why does symmetry force the eigenvalues to be real, when a general real matrix need not have any?
- Why can the eigenvectors always be chosen orthogonal, and what does that mean geometrically?
- What is the difference between a symmetric matrix and a positive definite one?

## Scope

Symmetric matrices, real eigenvalues, orthogonal diagonalization, the spectral theorem, quadratic forms, positive definite, positive semi-definite and indefinite classification, criteria for definiteness including eigenvalues, pivots and leading minors, Cholesky factorization, ellipsoids and principal axes, covariance as a geometric object, and the Rayleigh quotient.

## Out of Scope

Normal and Hermitian operators in full generality, the complex spectral theorem beyond a statement, matrix analysis of functions of matrices, and semidefinite programming.

## Dependencies

Eigenvalues and diagonalization for the machinery, inner products and orthogonality for the orthogonal part. It is the direct prerequisite of the SVD. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `why-symmetry-forces-real-eigenvalues` — The proof, which is short and worth reading, and what it says about the geometry.
- `the-spectral-theorem` — Statement, hypotheses, proof, and the explicit list of what fails without symmetry.
- `orthogonal-diagonalization-in-practice` — The decomposition computed, with the orthogonality of the computed eigenvectors measured rather than assumed.
- `quadratic-forms-are-ellipsoids` — The form, the surface it defines, and the axes that the spectral theorem hands you.
- `positive-definite-semi-definite-indefinite` — Three classes, their geometric shapes, and the classification tests.
- `criteria-for-definiteness` — Eigenvalues, pivots and leading principal minors, with the cost of each test compared.
- `cholesky-as-a-definiteness-oracle` — The factorization, and why its failure is the cheapest reliable definiteness test.
- `covariance-as-a-geometric-object` — A covariance matrix read as an ellipsoid, prepared here and used by PCA later.
- `the-rayleigh-quotient` — The variational characterization of eigenvalues, and why it matters for iterative methods.

## Spectra Milestone

Spectra v10. Symmetric eigensolver, orthogonal diagonalization, quadratic form classification, Cholesky, and the ellipsoid visualization of a quadratic form.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| A real symmetric matrix has only real eigenvalues | `proved` | Short proof through the complex inner product, included in full. |
| Spectral theorem for real symmetric matrices | `proved` | Every real symmetric matrix is orthogonally diagonalizable. Proved, with each hypothesis exercised. |
| Eigenvectors of a symmetric matrix for distinct eigenvalues are orthogonal | `proved` | A three-line proof that carries most of the intuition for the theorem. |
| A symmetric matrix is positive definite if and only if all its eigenvalues are positive | `proved` | Proved in both directions through the spectral decomposition. |
| Cholesky factorization exists if and only if the matrix is positive definite | `proved` | Constructive proof; the algorithm and the theorem are the same object. |
| Sylvester's criterion | `cited` | Cited to Horn and Johnson; the proof is longer than its pedagogical value at this point and the atlas says so. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- A symmetric matrix produces eigenvalues with zero imaginary part to within a declared tolerance.
- The norm of A minus Q Lambda Q transpose stays within a declared tolerance.
- The norm of Q transpose Q minus the identity stays within a declared tolerance.
- Cholesky succeeds exactly on the inputs classified as positive definite, and the boundary cases are reported rather than hidden.

## Numerical Failure Modes

Definiteness is a boundary condition and floating point sits on boundaries badly. A matrix that is positive definite by a margin smaller than the rounding error can fail Cholesky, and a semi-definite matrix can appear indefinite with a tiny negative eigenvalue. Both are demonstrated with seeded examples.

## Misconceptions Addressed

- "Symmetric means positive definite." Symmetry gives real eigenvalues; definiteness additionally requires them to be positive.
- "A tiny negative eigenvalue means the matrix is indefinite." On a semi-definite matrix it usually means rounding, and distinguishing the cases needs a declared tolerance.
- "The spectral theorem is a special case that rarely applies." Covariance, Gram, Hessian and Laplacian matrices are all symmetric.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 7 — Primary source for the spectral theorem in the operator formulation.
- Roger A. Horn and Charles R. Johnson, *Matrix Analysis*, 2nd edition, Cambridge, 2012, chapters 4 and 7 — Primary source for definiteness criteria and quadratic forms.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, chapter 6 — Used for the geometric ellipsoid reading and the concrete examples.

**Connects to:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]] · [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Eigenvalues, Eigenvectors & Diagonalization]] · [[linear-algebra/spectra-roadmap|Spectra]]
