---
title: Linear Maps & Their Matrices
description: Linearity as a severe and useful restriction, determination by the action on a basis, kernel and image, isomorphisms, and the geometric catalogue: rotation, reflection, scaling, shear, projection.
tags: [linear-algebra, maps, branch-index]
order: 25
updated: 2026-07-24
featured: false
draft: false
---

# Linear Maps & Their Matrices

## Introduction

A linear map is a function that respects addition and scaling. That single restriction is severe enough that the map is completely determined by what it does to a basis, which is where matrices come from.

## Why It Matters

This is where the atlas's central correction lands. A matrix is not a table of numbers: it is the record of where a linear map sends the vectors of a chosen basis. Every column is an image. Without a declared basis, the table is meaningless.

## Mental Model

Say what the map does to each basis vector. Write those images as columns. That is the matrix. Everything else, including the multiplication rule, follows.

## Questions This Branch Answers

- Why does linearity, which looks like a mild condition, pin down the whole function from finitely many values?
- Where does the matrix come from, and why are the columns images of basis vectors?
- Which familiar geometric operations are linear, and which look linear but are not?

## Scope

The definition of a linear map, determination by the action on a basis, construction of the matrix, kernel and image as subspaces, injectivity through the kernel, isomorphisms, the geometric catalogue of rotation, reflection, scaling, shear and projection, and non-linear maps such as translation as a deliberate contrast.

## Out of Scope

Affine maps and homogeneous coordinates beyond the sentence needed to explain why translation is not linear, multilinear algebra and tensors, and general operator theory.

## Dependencies

Coordinates, change of basis and similarity. It feeds matrix algebra, elimination, and every structural result that follows. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `what-linearity-actually-forbids` — The definition read as a constraint, with the surprising amount of freedom it removes made explicit.
- `a-map-is-determined-by-a-basis` — The theorem that makes finite matrices possible, proved and then implemented.
- `why-a-matrix-is-not-a-table-of-numbers` — The core misconception note of the atlas: the columns are images and the basis is part of the object.
- `kernel-and-image-as-subspaces` — Both proved to be subspaces, and the kernel shown to detect injectivity.
- `isomorphisms-and-what-they-preserve` — When two spaces are the same for every purpose linear algebra can see.
- `rotation-reflection-scaling-shear` — The geometric catalogue, each derived from its action on a basis rather than quoted.
- `projection-as-a-linear-map` — Projection introduced structurally here, before inner products give it its orthogonal form.
- `translation-is-not-linear` — The instructive non-example, and why graphics libraries add a coordinate to work around it.
- `linearity-as-a-property-test` — Linearity checked by property-based testing rather than by inspection, with the generators stated.

## Spectra Milestone

Spectra v2. Linear maps as first-class functions, linearity verified by property testing, and the matrix derived from the action on a declared basis.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| A linear map is determined by its values on a basis | `proved` | Existence and uniqueness both proved; this is what makes a matrix representation possible at all. |
| The kernel and the image are subspaces | `proved` | Two applications of the subspace test. |
| A linear map is injective if and only if its kernel is trivial | `proved` | Proved in both directions and used constantly afterwards. |
| A linear map between spaces of the same finite dimension is injective if and only if it is surjective | `proved` | A finite-dimensional result with no infinite-dimensional analogue, and the atlas says so. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- T(ax + by) equals aT(x) + bT(y) for randomly generated scalars and vectors, exactly over the rationals and within tolerance over floats.
- The matrix built from the action on a basis reproduces the map on every test vector.
- A map is rejected as non-linear when the property test finds a counterexample, and the counterexample is reported.

## Numerical Failure Modes

Verifying linearity numerically is a tolerance decision. A map that is linear in exact arithmetic will fail an exact equality test in floating point, so the property test declares a norm and a tolerance and justifies both.

## Misconceptions Addressed

- "A matrix is a two-dimensional array." An array is a storage layout; a matrix is a representation of a map in a basis.
- "Linear means the graph is a straight line." `f(x) = x + 1` has a straight graph and is not linear.
- "The columns of a matrix are just the data." They are the images of the basis vectors, and knowing that makes matrix multiplication derivable.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 3 — Primary source for the map-before-matrix development this branch follows.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, chapter 8 — Primary source for the geometric catalogue and the transformation examples.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces*, chapters on transformations — Used for the structural statements about kernel, image and isomorphism.

**Connects to:** [[linear-algebra/matrix-algebra-composition-and-inverses/index|Matrix Algebra, Composition & Inverses]] · [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rank, Nullspace & the Four Subspaces]] · [[linear-algebra/spectra-roadmap|Spectra]]
