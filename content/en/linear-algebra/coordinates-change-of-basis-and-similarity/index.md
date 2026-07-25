---
title: Coordinates, Change of Basis & Similarity
description: The most underrated idea in the subject: one object, many representations. Change-of-basis matrices, their invertibility, similarity, and the invariants that survive a change of coordinates.
tags: [linear-algebra, spaces, branch-index]
order: 24
updated: 2026-07-24
featured: false
draft: false
---

# Coordinates, Change of Basis & Similarity

## Introduction

The same vector has different coordinates in different bases, and the same linear map has different matrices. Change of basis is the dictionary between representations, and it is the most underrated idea in the subject.

## Why It Matters

Diagonalization is a change of basis. Principal component analysis is a change of basis. The spectral theorem says a symmetric matrix becomes diagonal in the right orthonormal basis. Every one of those results is unreadable until change of basis is second nature.

## Mental Model

A vector is a fact. Its coordinates are a description of that fact in a chosen language. Change of basis translates between languages; similarity is what a linear map's matrix looks like after translation.

## Questions This Branch Answers

- If the coordinates change, what exactly stayed the same?
- Why is a change-of-basis matrix always invertible?
- Which properties of a matrix are properties of the map, and which are artefacts of the basis?

## Scope

Coordinate vectors, the change-of-basis matrix and its construction, invertibility of change of basis, the same map represented in different bases, the similarity relation, invariants under similarity including trace, determinant, rank and the characteristic polynomial, and why this idea is the key to diagonalization.

## Out of Scope

Tensor transformation rules, covariance and contravariance as a formalism, and differential geometry. The distinction is noted where it would otherwise cause confusion and left there.

## Dependencies

Span, independence, basis and dimension. It is the prerequisite for reading diagonalization and the spectral theorem as anything other than a formula. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `coordinates-are-not-the-vector` — One vector, three bases, three different coordinate lists, and the invariant that survives all three.
- `building-the-change-of-basis-matrix` — Constructed from the action on basis vectors rather than memorized, with the column convention stated explicitly.
- `why-change-of-basis-is-invertible` — Proved rather than asserted, and connected back to the bijection results.
- `one-map-many-matrices` — The same linear map written in several bases, with the geometry held fixed and the numbers changing.
- `similarity-as-a-change-of-viewpoint` — Similarity defined, shown to be an equivalence relation, and read as sameness up to renaming.
- `invariants-under-similarity` — Trace, determinant, rank and characteristic polynomial: what survives translation, and why that makes them meaningful.
- `choosing-a-basis-that-simplifies-the-problem` — The strategic move that underlies diagonalization, PCA and the SVD, isolated before those topics arrive.
- `basis-mismatch-as-a-class-of-bug` — A software failure mode: two modules agreeing on numbers while disagreeing on what the numbers mean.

## Spectra Milestone

Spectra v1 and v2. Change-of-basis matrices at v1; at v2 the representation layer refuses any matrix whose basis is not declared, which turns the central thesis into a type error.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| A change-of-basis matrix is invertible | `proved` | Proved from the fact that both bases span the space. |
| Similarity is an equivalence relation | `proved` | Reflexive, symmetric and transitive, proved directly. |
| Similar matrices have the same trace, determinant, rank and characteristic polynomial | `proved` | Each proved separately; together they define what it means to be a property of the map. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Converting a vector to coordinates and back returns the original exactly over the rationals.
- The change-of-basis matrix from B to C is the inverse of the one from C to B.
- The same map represented in two bases produces similar matrices, verified numerically within a declared tolerance.
- Any matrix without a declared basis is rejected by the representation layer.

## Numerical Failure Modes

Composing many changes of basis multiplies conditioning. A poorly conditioned basis amplifies error at every round-trip, and the atlas measures the drift over repeated conversions rather than assuming it away.

## Misconceptions Addressed

- "The coordinates are the vector." They are a description relative to a choice.
- "Change of basis is just multiplying by some matrix." It is a specific matrix determined by two bases, and getting its direction backwards is the most common error in the subject.
- "Similar matrices are equal after simplification." They represent the same map and are generally not equal.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 3 — Primary source for the operator-first treatment of representation and similarity.
- Kenneth Hoffman and Ray Kunze, *Linear Algebra*, 2nd edition, chapter 3 — Primary source for the explicit change-of-basis formalism and its index conventions.
- Gilbert Strang, MIT 18.06 lecture notes — Used for the concrete worked examples and the column-picture intuition.

**Connects to:** [[linear-algebra/linear-maps-and-their-matrices/index|Linear Maps & Their Matrices]] · [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Eigenvalues, Eigenvectors & Diagonalization]] · [[linear-algebra/spectra-roadmap|Spectra]]
