---
title: Projections, Least Squares & QR
description: Orthogonal projection and its idempotent symmetric matrix, the normal equations, QR by Gram-Schmidt and by Householder, least squares as geometry, and why QR beats the normal equations.
tags: [linear-algebra, structure, branch-index]
order: 31
updated: 2026-07-24
featured: false
draft: false
---

# Projections, Least Squares & QR

## Introduction

When a system has no solution, the honest response is to find the point in the reachable set closest to the target. That point is an orthogonal projection, and least squares is that projection written as an algorithm.

## Why It Matters

Linear regression is not a statistical incantation: it is the orthogonal projection of a data vector onto a column space. Seeing it geometrically explains why the residual is orthogonal to the fit, why adding a column can never increase the residual, and why the normal equations are a numerically bad idea.

## Mental Model

Drop a perpendicular from the target onto the subspace. The foot of the perpendicular is the best approximation, and the leftover is orthogonal to everything you could have reached.

## Questions This Branch Answers

- Why is the closest point the one whose residual is orthogonal to the subspace?
- Why do the normal equations square the condition number, and what does that cost in digits?
- What does QR give you that elimination does not?

## Scope

Orthogonal projection onto a subspace, the projection matrix and its idempotence and symmetry, the normal equations, QR factorization by Gram-Schmidt and by Householder reflections, least squares through QR, residuals, linear regression as geometry rather than statistics, and the accuracy comparison between the two routes.

## Out of Scope

Statistical inference, confidence intervals, hypothesis testing, regularization theory and the bias-variance decomposition. Those belong to Mathematics Atlas III and are named as such wherever a reader might expect them here.

## Dependencies

Inner products, norms and orthogonality. It supports the SVD, the pseudoinverse and the embeddings work. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `the-closest-point-is-an-orthogonal-projection` — The characterization proved, and the picture that makes it inevitable.
- `projection-matrices-are-idempotent-and-symmetric` — Both properties proved, and each one interpreted geometrically.
- `the-normal-equations` — Derived from orthogonality of the residual, and immediately flagged as the numerically inferior route.
- `qr-by-gram-schmidt` — The factorization read off the orthogonalization, with its stability caveat carried over.
- `qr-by-householder-reflections` — Reflections instead of projections, why they are stable, and the operation count.
- `least-squares-through-qr` — The algorithm, the residual it reports, and what it does when the columns are dependent.
- `linear-regression-is-geometry` — The statistical vocabulary mapped onto the geometric objects, with the statistics itself deferred.
- `residuals-and-what-they-prove` — A small residual proves backward stability and not accuracy, restated in the least-squares setting.
- `normal-equations-versus-qr-measured` — The same ill-conditioned problem solved both ways, with the digit loss counted.

## Spectra Milestone

Spectra v7. Orthogonal projection, projection matrices, normal equations, QR by both routes, least squares, and a conditioning study that quantifies the difference.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| The orthogonal projection onto a subspace exists and is unique | `proved` | Existence by construction from an orthonormal basis, uniqueness by the orthogonality characterization. |
| The projection matrix satisfies P squared equals P and P equals P transpose | `proved` | Both proved directly from the construction. |
| The least-squares solution satisfies the normal equations | `proved` | Derived from orthogonality of the residual to the column space. |
| Every matrix has a QR factorization | `proved` | Constructive proof through Householder reflections. |
| Householder QR is backward stable | `cited` | Cited to Higham and Trefethen; the full analysis is deferred and the deferral is stated. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- P squared equals P within a declared tolerance.
- P equals P transpose within a declared tolerance.
- The residual is orthogonal to the column space within a declared tolerance.
- On an ill-conditioned input, the QR route produces a smaller forward error than the normal equations, and the experiment reports both.

## Numerical Failure Modes

Forming A transpose A squares the condition number, which halves the number of correct digits. On a matrix with a condition number of ten to the eighth, the normal equations return a solution with no correct digits while QR still returns roughly eight.

## Misconceptions Addressed

- "Projection and normalization are the same kind of operation." Projection changes which subspace you are in; normalization changes only length.
- "The normal equations are the definition of least squares." They are one characterization, and the worst one to compute with.
- "Least squares needs statistics to make sense." It needs an inner product. The statistics is a separate, later layer.

## Primary Sources

- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 7 to 11 and 18 to 19 — Primary source for QR, least squares and the conditioning comparison.
- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 6 — Primary source for the structural treatment of orthogonal projection.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, chapter 5 — Primary source for Householder QR and its computational organization.

**Connects to:** [[linear-algebra/inner-products-norms-and-orthogonality/index|Inner Products, Norms & Orthogonality]] · [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]] · [[linear-algebra/spectra-roadmap|Spectra]]
