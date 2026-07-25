---
title: Eigenvalues, Eigenvectors & Diagonalization
description: Invariant directions, the characteristic polynomial and why it is never the numerical method, algebraic versus geometric multiplicity, defective matrices, power iteration, and the QR algorithm.
tags: [linear-algebra, spectral, branch-index]
order: 32
updated: 2026-07-24
featured: false
draft: false
---

# Eigenvalues, Eigenvectors & Diagonalization

## Introduction

Most vectors get rotated by a linear map. A few keep their direction and are only stretched. Those directions are the eigenvectors, the stretch factors are the eigenvalues, and finding them is finding the coordinate system in which the map is trivial.

## Why It Matters

Repeated application of a matrix, the long-run behaviour of a Markov chain, the stability of an iteration and the principal axes of a quadratic form are all eigenvalue questions. The eigenvalue is what survives every change of basis, which is why it describes the map and not the representation.

## Mental Model

Look for the lines the map leaves alone. On each such line the map is multiplication by a number. If there are enough such lines to form a basis, the map is diagonal in that basis and everything about it becomes easy.

## Questions This Branch Answers

- What does an eigenvector mean geometrically, and why does the definition require a non-zero vector?
- Why does the atlas refuse to compute eigenvalues from the characteristic polynomial?
- What is a defective matrix, and what goes wrong when diagonalization is impossible?

## Scope

The definition and its geometric meaning, invariant lines, the characteristic polynomial as theory and its rejection as an algorithm, algebraic and geometric multiplicity, diagonalization and its conditions, defective matrices, awareness of Jordan form, complex eigenvalues as rotation, powers of matrices and asymptotic behaviour, power iteration, inverse iteration and the QR algorithm.

## Out of Scope

Full Jordan canonical form theory, operator spectra in infinite dimension, Perron-Frobenius theory beyond a mention, and the convergence analysis of the shifted QR algorithm.

## Dependencies

Coordinates, change of basis and similarity, which is what makes diagonalization readable. It leads directly to the spectral theorem and the SVD. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `the-lines-a-map-leaves-alone` — Eigenvectors introduced as invariant directions, with a drawn example before any equation.
- `the-eigenvalue-equation-and-why-v-must-be-non-zero` — The definition read carefully, including why the zero vector is excluded and what would break otherwise.
- `the-characteristic-polynomial-as-theory` — Where it comes from, what it proves, and why proving existence is not the same as computing.
- `why-nobody-computes-eigenvalues-from-the-polynomial` — Root-finding is ill-conditioned; a worked example shows roots moving under a perturbation in the last digit.
- `algebraic-and-geometric-multiplicity` — The two counts, the inequality between them, and the case where they differ.
- `diagonalization-and-its-conditions` — When an eigenbasis exists, and what diagonalization buys once it does.
- `defective-matrices-and-jordan-awareness` — The matrices that cannot be diagonalized, with Jordan form named and deferred.
- `complex-eigenvalues-are-rotations` — The real two-by-two rotation with no real eigenvector, and what the complex pair encodes.
- `powers-of-matrices-and-long-run-behaviour` — Why the largest eigenvalue dominates, and what that predicts about an iteration.
- `power-iteration-inverse-iteration-and-qr` — Three algorithms, what each converges to, and the assumptions each one needs.

## Spectra Milestone

Spectra v9. Power iteration, inverse iteration, the QR algorithm, multiplicity detection and defective-matrix handling, with convergence and residual reported for every run.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Every linear operator on a non-zero finite-dimensional complex vector space has an eigenvalue | `proved` | Proved by Axler's polynomial argument, which avoids determinants entirely. |
| Eigenvectors for distinct eigenvalues are linearly independent | `proved` | Proved by induction; it is the reason distinct eigenvalues guarantee diagonalizability. |
| Geometric multiplicity is at most algebraic multiplicity | `proved` | Proved directly, and the strict case exhibited with a defective matrix. |
| Similar matrices have the same eigenvalues | `proved` | Immediate from the definition of similarity, and the reason eigenvalues describe the map. |
| The trace is the sum of the eigenvalues and the determinant is their product | `proved` | Both proved from the characteristic polynomial, with multiplicity counted correctly. |
| Convergence of the unshifted QR algorithm | `deferred` | Genuinely beyond the level at which the algorithm first appears. Cited to Trefethen and Bau, and explicitly not proved here. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- The norm of Av minus lambda v stays within a declared tolerance for every computed pair.
- The trace equals the sum of computed eigenvalues within a declared tolerance.
- The determinant equals the product of computed eigenvalues within a declared tolerance.
- Similar matrices produce the same eigenvalues within a declared tolerance.

## Numerical Failure Modes

Eigenvalues of non-symmetric matrices can be extremely sensitive to perturbations: a change in the last bit of one entry can move an eigenvalue by an amount governed by the eigenvector condition number. Nearly defective matrices are the worst case, and Spectra exhibits one.

## Misconceptions Addressed

- "Eigenvalues and singular values are two names for the same thing." They coincide only for symmetric positive semi-definite matrices, and the atlas keeps them apart everywhere else.
- "Every matrix can be diagonalized." Defective matrices exist and are not exotic.
- "Complex eigenvalues mean something went wrong." They mean the map rotates, which is a perfectly ordinary thing for a map to do.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 5 — Primary source for the determinant-free existence proof and the structural treatment.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 24 to 29 — Primary source for the numerical algorithms and their conditioning.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, chapter 7 — Primary source for the practical organization of eigenvalue computation.

**Connects to:** [[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Symmetric Matrices, Spectral Theorem & Quadratic Forms]] · [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordinates, Change of Basis & Similarity]] · [[linear-algebra/spectra-roadmap|Spectra]]
