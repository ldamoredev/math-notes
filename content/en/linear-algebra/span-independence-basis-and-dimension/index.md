---
title: Span, Independence, Basis & Dimension
description: Linear combination, span, dependence, the basis and dimension theorems, coordinate vectors, extension and reduction to a basis, and why the standard basis is a convention rather than a privilege.
tags: [linear-algebra, spaces, branch-index]
order: 23
updated: 2026-07-24
featured: false
draft: false
---

# Span, Independence, Basis & Dimension

## Introduction

A basis is the smallest set of directions that still reaches everywhere in a space. Dimension is how many directions that takes, and the fact that the number does not depend on which basis you pick is a theorem, not an observation.

## Why It Matters

Coordinates only exist once a basis is fixed. Rank, nullity, numerical rank, principal components and the number of independent features in a dataset are all the same question asked in different vocabulary: how many directions are genuinely there?

## Mental Model

Span is everything you can build by combining. Independence is the absence of redundancy. A basis is span plus independence: enough to reach everything, with nothing wasted.

## Questions This Branch Answers

- Why does every basis of the same space have the same number of elements?
- How do you decide whether a set is independent, and what does the answer become in floating point?
- Why is the standard basis a convention rather than a distinguished object?

## Scope

Linear combinations, span as the smallest containing subspace, dependence and independence, the Steinitz exchange lemma, existence of a basis in finite dimension, the dimension theorem, coordinate vectors, extending an independent set to a basis, reducing a spanning set to a basis, and awareness of infinite-dimensional bases.

## Out of Scope

Hamel bases in infinite dimension, Zorn's lemma and the axiom of choice, Schauder bases and functional analysis. Mentioned so the reader knows the finite-dimensional restriction is real, then left alone.

## Dependencies

Vectors, vector spaces and axioms. It is the direct prerequisite of coordinates and change of basis, and indirectly of everything else. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `linear-combination-and-span` — Span defined as the set of all combinations and proved to be the smallest subspace containing the generators.
- `independence-as-the-absence-of-redundancy` — Independence stated as a uniqueness property of representation rather than as a determinant test.
- `the-exchange-lemma` — The technical engine behind the dimension theorem, proved carefully because everything downstream leans on it.
- `every-basis-has-the-same-size` — The dimension theorem, and why the result is surprising enough to deserve a proof.
- `coordinates-relative-to-a-basis` — The isomorphism between an n-dimensional space and the coordinate space, and what it does and does not preserve.
- `the-standard-basis-is-not-special` — Why e1 through en are convenient, not privileged, and what changes when you stop treating them as the default.
- `extending-and-reducing-to-a-basis` — Two constructive procedures, implemented, with the choices they make made explicit.
- `numerical-independence-needs-a-tolerance` — Where exact independence and computed independence separate, and why a threshold is a modelling decision.
- `infinite-dimensional-bases-awareness` — What stops working without finite dimension, stated honestly and then set aside.

## Spectra Milestone

Spectra v1. Span, an independence test, basis extraction, dimension, coordinate vectors and change-of-basis matrices, with exact and floating-point backends behind one interface.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| Steinitz exchange lemma | `proved` | Proved in full; it is the machinery that makes the dimension theorem work. |
| Every basis of a finite-dimensional space has the same number of elements | `proved` | Proved from the exchange lemma. This is the theorem that makes dimension well defined. |
| Any n+1 vectors in an n-dimensional space are dependent | `proved` | An immediate corollary, and the first result the property tests exercise. |
| Coordinates relative to a basis are unique | `proved` | Uniqueness proof; without it, coordinate vectors are not well defined. |
| Every spanning set contains a basis, and every independent set extends to one | `proved` | Both constructive, and both implemented at v1. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Coordinates round-trip exactly over the rational implementation: coordinates then reconstruction returns the original vector.
- A basis of an n-dimensional space has exactly n elements.
- Any n+1 vectors in an n-dimensional space are reported as dependent.
- A change-of-basis matrix is invertible, and its inverse is the change of basis in the other direction.

## Numerical Failure Modes

Independence testing in floating point is a rank decision in disguise. Nearly dependent vectors are reported as independent when the pivot threshold is too small and as dependent when it is too large, and neither answer is wrong without a declared tolerance.

## Misconceptions Addressed

- "Independence means no vector is a multiple of another." That is pairwise independence, which is strictly weaker.
- "The standard basis is the real one and others are transformations of it." No basis is distinguished by the axioms.
- "Testing independence is exact." It is exact over the rationals and a tolerance decision over floats.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 2 — Primary source for span, independence, basis and the dimension theorem without determinants.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, chapter 3 — Primary source for the concrete column-space reading of the same material.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, SIAM, 1997, lectures 4 to 6 — Primary source for the numerical-rank version of the independence question.

**Connects to:** [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordinates, Change of Basis & Similarity]] · [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]] · [[linear-algebra/spectra-roadmap|Spectra]]
