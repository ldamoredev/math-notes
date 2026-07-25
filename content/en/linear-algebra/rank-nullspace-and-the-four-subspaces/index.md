---
title: Rank, Nullspace & the Four Subspaces
description: Rank and nullity, column space, row space, nullspace, left nullspace, their orthogonality relations, the fundamental theorem of linear algebra, and why numerical rank is a function of a declared tolerance.
tags: [linear-algebra, structure, branch-index]
order: 28
updated: 2026-07-24
featured: false
draft: false
---

# Rank, Nullspace & the Four Subspaces

## Introduction

A linear map from an n-dimensional space carves both its domain and its codomain into two subspaces each. Those four subspaces, their dimensions and their orthogonality relations, are the complete structural description of the map.

## Why It Matters

Rank is the honest answer to how much information a matrix carries. Whether a system is solvable, whether a least-squares problem is determined, how many principal components a dataset really has, and whether a model is over-parameterized are all rank questions.

## Mental Model

The domain splits into the directions that survive and the directions that are annihilated. The codomain splits into what is reachable and what is not. Rank counts the surviving directions, and the split is orthogonal once an inner product exists.

## Questions This Branch Answers

- Why must rank plus nullity equal the number of columns, and not something that depends on the matrix?
- Why is the row space orthogonal to the nullspace, and what does that mean for the solution set?
- What is numerical rank, and why can it not be defined without a tolerance?

## Scope

Rank and nullity, computing a basis for the nullspace, column space, row space, left nullspace, the rank-nullity theorem, the orthogonality relations between the four subspaces, the fundamental theorem of linear algebra, the general solution of a system as particular plus homogeneous, and numerical rank through singular values or pivot thresholds.

## Out of Scope

Rank over rings and modules, matroid theory, and the algebraic-geometry reading of determinantal varieties.

## Dependencies

Linear systems, elimination and factorization for the computation; linear maps for the meaning. Orthogonality is refined later once inner products exist. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `rank-as-the-number-of-surviving-directions` — Rank defined through the image rather than through pivot counting, then shown to agree with pivot counting.
- `the-nullspace-and-what-it-explains` — The nullspace as the ambiguity of a solution, and its basis read off the echelon form.
- `rank-nullity-proved` — The theorem proved from a basis extension argument, not from row reduction.
- `row-space-equals-column-space-dimension` — The result that row rank equals column rank, which is surprising and deserves its proof.
- `the-left-nullspace-and-unsolvability` — The subspace that tells you exactly which right-hand sides are impossible.
- `the-four-subspaces-and-their-angles` — The full orthogonality picture, stated once an inner product is available.
- `particular-plus-homogeneous` — The structure of every solution set, and why solvers should expose it.
- `numerical-rank-is-a-tolerance-decision` — Where exact rank and computed rank part company, with the threshold made an explicit parameter.

## Spectra Milestone

Spectra v4. Reduced row echelon form, rank, a nullspace basis, all four subspaces, and a rank routine whose tolerance is a required argument rather than a hidden constant.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Rank-nullity theorem | `proved` | Proved by extending a basis of the kernel to a basis of the domain. |
| Row rank equals column rank | `proved` | Proved directly; the result is not obvious and the atlas does not pretend it is. |
| The row space is the orthogonal complement of the nullspace | `proved` | Proved once inner products are available, and used to characterize the minimum-norm solution. |
| The column space is the orthogonal complement of the left nullspace | `proved` | Same argument applied to the transpose. |
| Ax = b is solvable exactly when b lies in the column space | `proved` | A restatement that turns solvability into a subspace membership question. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- rank plus nullity equals the number of columns.
- Every nullspace basis vector satisfies Ax = 0 within a declared tolerance.
- Row space vectors are orthogonal to nullspace vectors within a declared tolerance.
- Numerical rank is reported together with the tolerance that produced it, and changing the tolerance changes the reported rank.

## Numerical Failure Modes

Rank computed with exact zero tests on floating-point pivots is meaningless. A nearly rank-deficient matrix reports full rank, and the resulting solution is dominated by noise. Rank determined through singular values with a stated threshold is the honest version.

## Misconceptions Addressed

- "Rank is the number of non-zero rows after elimination." That is a procedure, and in floating point the procedure needs a threshold.
- "Full rank means well conditioned." A matrix can have full rank and a condition number of ten to the twelfth.
- "The nullspace is just the zero vector for most matrices." For any matrix with more columns than rows it is not, and that case is the common one in data work.

## Primary Sources

- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, chapter 4, and MIT 18.06 — Primary source for the four-subspaces framing, which is Strang's signature contribution.
- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 3 — Primary source for the rank-nullity proof by basis extension.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lecture 5 — Primary source for numerical rank and its dependence on a threshold.

**Connects to:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]] · [[linear-algebra/projections-least-squares-and-qr/index|Projections, Least Squares & QR]] · [[linear-algebra/spectra-roadmap|Spectra]]
