---
title: Inner Products, Norms & Orthogonality
description: Inner products axiomatically, norms and metrics, Cauchy-Schwarz, angle and cosine similarity, orthogonal complements, orthonormal bases, orthogonal matrices as isometries, and Gram-Schmidt in both forms.
tags: [linear-algebra, structure, branch-index]
order: 30
updated: 2026-07-24
featured: false
draft: false
---

# Inner Products, Norms & Orthogonality

## Introduction

A vector space has no notion of length or angle until you add one. An inner product is that addition, and once it exists, geometry, projection, least squares, the spectral theorem and cosine similarity all become available.

## Why It Matters

Cosine similarity in a retrieval system is an inner product on normalized vectors, and nothing more. Understanding it as geometry rather than as a formula is what lets you reason about normalization, anisotropy and the difference between distance and angle.

## Mental Model

An inner product assigns a number to a pair of vectors, is symmetric, is linear in each slot, and is positive on non-zero vectors. Length is the square root of a vector with itself; angle is defined so that Cauchy-Schwarz makes the cosine legal.

## Questions This Branch Answers

- Why do exactly these axioms give you a usable notion of angle?
- What does Cauchy-Schwarz actually assert, and why is it the inequality that makes angle definable?
- Why does classical Gram-Schmidt lose orthogonality, and what does the modified version change?

## Scope

The inner product axioms, the dot product as one instance, norms and normed spaces, the L1, L2, L-infinity and Frobenius norms, Cauchy-Schwarz, the triangle inequality, angle and cosine similarity, orthogonality and orthogonal complements, orthonormal bases, orthogonal matrices as isometries, and classical and modified Gram-Schmidt.

## Out of Scope

Hilbert spaces and completeness, Banach spaces, general metric topology, and reproducing kernel Hilbert spaces. The kernel trick is named where it would otherwise confuse and is not developed.

## Dependencies

Vector spaces and bases. It is the prerequisite for projection, least squares, the spectral theorem and everything in the embeddings branch. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `what-an-inner-product-adds-to-a-vector-space` — The axioms, motivated by what is needed for length and angle to behave.
- `norms-and-what-each-one-measures` — L1, L2, L-infinity and Frobenius, with the shape of each unit ball drawn and the use case of each stated.
- `cauchy-schwarz-and-why-angle-is-legal` — The inequality, its proof, and the fact that it is what allows the cosine to be defined at all.
- `the-triangle-inequality` — Proved from Cauchy-Schwarz, and connected to the norm axioms.
- `angle-and-cosine-similarity` — Cosine similarity derived as geometry, long before any mention of embeddings.
- `orthogonality-and-orthogonal-complements` — The complement as a subspace, and the decomposition it induces.
- `orthonormal-bases-and-why-they-are-easier` — Coordinates become inner products, and the change-of-basis matrix becomes its own transpose.
- `orthogonal-matrices-are-isometries` — Norm preservation proved, and the consequence that orthogonal transformations do not amplify error.
- `classical-gram-schmidt-and-its-failure` — The algorithm, then a matrix on which it visibly loses orthogonality, measured in the Frobenius norm.
- `modified-gram-schmidt-and-what-it-fixes` — The reordering, why it helps, and the honest statement that it still is not as good as Householder.

## Spectra Milestone

Spectra v6. Abstract inner product, the four norms, cosine similarity, both Gram-Schmidt variants, and a measurement of the loss of orthogonality for each.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Cauchy-Schwarz inequality | `proved` | Proved by the standard quadratic argument, with the equality case characterized. |
| The triangle inequality | `proved` | Derived from Cauchy-Schwarz. |
| Pythagoras for orthogonal vectors | `proved` | A three-line proof that makes the geometry of projection immediate. |
| Orthogonal matrices preserve the 2-norm | `proved` | Proved from the adjoint property of the transpose. |
| Every finite-dimensional inner product space has an orthonormal basis | `proved` | Proved constructively by Gram-Schmidt, which is why the proof is also the algorithm. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Cauchy-Schwarz holds for all generated pairs, within a declared tolerance over floats.
- The triangle inequality holds for all generated pairs, within a declared tolerance.
- Orthogonal matrices preserve the 2-norm within a tolerance justified by machine epsilon.
- The measured value of the norm of Q transpose Q minus the identity stays below a declared, algorithm-dependent tolerance, and the two Gram-Schmidt variants declare different tolerances.

## Numerical Failure Modes

Classical Gram-Schmidt loses orthogonality proportionally to the square of the condition number; modified Gram-Schmidt loses it proportionally to the condition number itself. Both are measured on the same input at Spectra v6 rather than compared by reputation.

## Misconceptions Addressed

- "Cosine similarity and Euclidean distance are different metrics with different meanings." On normalized vectors they induce the same ranking, and the atlas proves it.
- "Normalizing is a preprocessing detail." It changes which geometry you are working in.
- "Gram-Schmidt is Gram-Schmidt." The classical and modified variants produce measurably different orthogonality on the same input.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 6 — Primary source for the axiomatic treatment of inner products and orthogonality.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 2, 3, 7 and 8 — Primary source for norms, orthogonal matrices and the Gram-Schmidt stability comparison.
- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd edition, chapter 19 — Primary source for the loss-of-orthogonality bounds quoted in this branch.

**Connects to:** [[linear-algebra/projections-least-squares-and-qr/index|Projections, Least Squares & QR]] · [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similarity & Semantic Geometry]] · [[linear-algebra/spectra-roadmap|Spectra]]
