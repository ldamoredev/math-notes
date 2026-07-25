---
title: Linear Systems, Elimination & Factorization
description: Row and column readings of a system, Gaussian elimination, echelon forms, pivots, partial pivoting and why it is not optional, LU and PLU, and why nobody inverts a matrix to solve a system.
tags: [linear-algebra, maps, branch-index]
order: 27
updated: 2026-07-24
featured: false
draft: false
---

# Linear Systems, Elimination & Factorization

## Introduction

Solving Ax = b is the oldest question in the subject and still the one most software gets subtly wrong. Elimination is the algorithm, LU is what elimination actually produces, and pivoting is what keeps it from falling apart.

## Why It Matters

Every regression, every physics step, every optimizer inner loop solves a linear system. The difference between a solver that reports a plausible wrong answer and one that reports a residual and a condition estimate is the difference between a demo and production.

## Mental Model

Elimination is a sequence of linear maps applied to A until it becomes triangular. Recording those maps gives L; the triangular result is U; permuting rows for stability gives P.

## Questions This Branch Answers

- What does elimination do to the geometry of the system, and why does the solution set survive it?
- Why is partial pivoting necessary even when no pivot is exactly zero?
- When a system has no solution or infinitely many, what should the solver return?

## Scope

Systems as a matrix equation, the row picture and the column picture, Gaussian elimination, row echelon and reduced row echelon form, pivots, partial pivoting and its necessity, LU and PLU factorization, forward and backward substitution, inconsistent and underdetermined systems, computational cost, and why an inverse is never formed to solve a system.

## Out of Scope

Sparse direct solvers and fill-reducing orderings beyond the introduction at Spectra v15, parallel and distributed factorization, and the internals of production LAPACK routines.

## Dependencies

Matrix algebra, composition and inverses. It feeds rank, the four subspaces, the determinant, and least squares. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `the-row-picture-and-the-column-picture` — Two readings of the same system, and the questions each one answers naturally.
- `elimination-as-a-sequence-of-linear-maps` — Row operations recognized as invertible linear maps, which is why the solution set is preserved.
- `echelon-and-reduced-echelon-form` — The two canonical forms, their uniqueness status, and what each is good for.
- `pivots-free-variables-and-solution-structure` — Reading the full solution set off the echelon form, including the inconsistent case.
- `why-partial-pivoting-is-not-optional` — A small pivot destroys accuracy without ever being zero, demonstrated with a two-by-two example.
- `lu-and-plu-factorization` — What elimination actually produces, and why storing it beats redoing it.
- `forward-and-backward-substitution` — The two triangular solves, their cost, and their backward stability.
- `no-solution-and-infinitely-many-solutions` — What a solver should return in each case, and why returning a vector regardless is a bug.
- `solve-do-not-invert` — The accuracy and cost comparison, measured on a conditioned family of matrices.

## Spectra Milestone

Spectra v3. Gaussian elimination, partial pivoting, LU and PLU, triangular solves, singularity detection and measured cost, plus a harness that compares pivoted and unpivoted runs.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Row operations preserve the solution set | `proved` | Proved by exhibiting the inverse of each elementary operation. |
| Every matrix has a PLU factorization with partial pivoting | `proved` | Constructive proof, which is simultaneously the algorithm. |
| Reduced row echelon form is unique | `proved` | Proved because uniqueness is what allows rank to be read off the form. |
| Triangular solves are backward stable | `cited` | Cited to Higham; the full analysis is beyond the level at which it first appears and the atlas says so. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- PA equals LU within a declared tolerance, with the norm stated.
- The residual of a computed solution is reported and never assumed to be zero.
- The multipliers produced by partial pivoting are bounded by one in absolute value.
- An inconsistent system is reported as inconsistent rather than returned as a least-squares answer without saying so.

## Numerical Failure Modes

Small pivots amplify error catastrophically. The Hilbert matrix produces a computed solution that is entirely wrong while its residual looks small, which is the canonical demonstration that a small residual is not evidence of a correct answer.

## Misconceptions Addressed

- "A small residual means an accurate solution." It means backward stability, and forward error also depends on conditioning.
- "Pivoting is only needed when a pivot is zero." A pivot that is merely small is enough to lose most of the available digits.
- "Elimination is exact because the operations are simple." Each operation rounds, and the roundings accumulate.

## Primary Sources

- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 20 to 22 — Primary source for elimination, pivoting and stability.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, chapter 3 — Primary source for LU, PLU and their computational organization.
- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd edition, SIAM, 2002, chapter 9 — Primary source for the error analysis of elimination and substitution.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, chapter 2 — Used for the row and column pictures and the concrete worked examples.

**Connects to:** [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Numerical Linear Algebra, Stability & Verification]] · [[linear-algebra/spectra-roadmap|Spectra]]
