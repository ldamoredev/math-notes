---
title: Vectors, Vector Spaces & Axioms
description: The eight axioms, what breaks when each is removed, subspaces, and the non-obvious spaces — polynomials, functions, matrices, sequences — that prove a vector is not a list of numbers.
tags: [linear-algebra, spaces, branch-index]
order: 22
updated: 2026-07-24
featured: false
draft: false
---

# Vectors, Vector Spaces & Axioms

## Introduction

A vector is not a list of numbers. A list of numbers is one possible representation of a vector once a basis has been chosen. The object itself is an element of a set closed under addition and scalar multiplication, obeying eight axioms.

## Why It Matters

Every result in this atlas is proved from the axioms, which means every result applies to every space satisfying them: polynomials, functions, matrices, sequences, and signals, not just arrows in the plane. That generality is the entire payoff of the abstraction, and it is invisible to anyone who thinks vectors are arrays.

## Mental Model

Take a set. Say what it means to add two elements and to scale one. If the eight axioms hold, everything linear algebra knows applies, and nothing else about the elements matters.

## Questions This Branch Answers

- What problem makes exactly these eight axioms the right ones, rather than seven or nine?
- What concretely breaks if you drop a single axiom?
- Why does treating a vector as a list of numbers stop working the moment you change basis?

## Scope

The arrow view, the list view, and the abstract view and why all three are needed; the eight axioms and a concrete failure for each removal; subspaces and the subspace test; non-obvious spaces including polynomials, real-valued functions, matrices and infinite sequences; spaces over different fields; direct sums; and awareness of quotient spaces.

## Out of Scope

Infinite-dimensional analysis, normed and Banach spaces as a subject, topology, and measure. Norms appear later as added structure, not as part of the vector space definition.

## Dependencies

Sets, functions, relations and structure, for the field axioms. It precedes basis and dimension, which cannot be stated without it. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `why-a-vector-is-not-a-list-of-numbers` — The central misconception of the subject, dismantled with a concrete change of basis where the list changes and the vector does not.
- `the-problem-that-forces-the-axioms` — Derive the axiom list from what you need in order to solve systems and combine solutions, instead of receiving it as a decree.
- `the-eight-axioms-one-at-a-time` — Each axiom stated, motivated, and then removed to see exactly which theorem collapses.
- `subspaces-and-the-three-line-test` — Why non-empty, closed under addition and closed under scaling is sufficient, and why the zero vector is the usual trap.
- `polynomials-as-a-vector-space` — The first space where the arrow picture is useless and the axioms still deliver everything.
- `functions-matrices-and-sequences-as-vectors` — Three more spaces that share every theorem with the plane, and what that buys an engineer.
- `spaces-over-different-fields` — Rationals, reals and complexes as scalars, and why the choice changes which theorems are available.
- `direct-sums-and-decomposition` — Splitting a space into independent pieces, the idea that later makes eigenspaces useful.
- `quotient-spaces-awareness` — What a quotient space is and why the atlas mentions it without developing it.

## Spectra Milestone

Spectra v0. A generic vector type over a field abstraction, the eight axioms as property tests over both exact rationals and floats, and at least one implemented space that is not R^n.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| The zero vector is unique | `proved` | A short uniqueness proof, used as the atlas's first worked example of that technique. |
| The additive inverse of a vector is unique | `proved` | Same technique, immediately reused so the pattern registers. |
| The scalar zero times any vector is the zero vector | `proved` | A result that looks like notation but is not: it must be derived, and the derivation shows the axioms doing work. |
| A non-empty subset closed under addition and scalar multiplication is a subspace | `proved` | The subspace test, proved and then used constantly. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Associativity, commutativity, identity and inverse hold exactly over the rational implementation.
- Distributivity holds exactly over the rational implementation.
- Floating-point addition violates associativity, and the atlas exhibits a concrete triple where it does.
- A dimension mismatch is a type-level or explicit runtime error, never a silent broadcast.

## Numerical Failure Modes

Floating-point addition is not associative, so `(a+b)+c` and `a+(b+c)` can differ. Cancellation between nearly equal magnitudes destroys significant digits. Both are demonstrated at v0 with concrete values rather than described in the abstract.

## Misconceptions Addressed

- "A vector is a list of numbers." The list is a representation in a chosen basis; the vector is the element.
- "A vector is an arrow with magnitude and direction." True in the plane, useless for a space of polynomials, and the axioms cover both.
- "The axioms are arbitrary bookkeeping." Removing any one of them breaks a specific theorem, and the atlas shows which.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, Springer, 2024, chapter 1 — Primary source for the abstract, determinant-free treatment this branch follows.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces*, 2nd edition, Springer, 1974 — Primary source for the axiomatic development and for its examples of non-obvious spaces.
- Gilbert Strang, *Introduction to Linear Algebra*, 6th edition, Wellesley-Cambridge Press, 2023, chapter 3 — Used for the concrete and geometric counterweight to the abstract treatment.

**Connects to:** [[linear-algebra/span-independence-basis-and-dimension/index|Span, Independence, Basis & Dimension]] · [[linear-algebra/sets-functions-relations-and-structure/index|Sets, Functions, Relations & Structure]] · [[linear-algebra/spectra-roadmap|Spectra]]
