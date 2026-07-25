---
title: Sets, Functions, Relations & Structure
description: Functions with explicit domain and codomain, injectivity and surjectivity, composition and inverses, equivalence relations, and the minimum group and field theory that makes scalars behave.
tags: [linear-algebra, language, branch-index]
order: 21
updated: 2026-07-24
featured: false
draft: false
---

# Sets, Functions, Relations & Structure

## Introduction

Before a vector space can be defined, three things must exist: a set to draw elements from, a notion of function with an explicit domain and codomain, and a field of scalars that behaves well enough for algebra to work.

## Why It Matters

Half the confusion in linear algebra comes from sloppy functions. A linear map is a function; kernel and image are the preimage of zero and the image of the domain; an isomorphism is a bijection that respects structure. None of that is available to a reader who thinks a function is a formula.

## Mental Model

A function is a rule together with its domain and codomain, and changing either one changes the function. A structure is a set plus operations plus the laws those operations obey. Scalars form a field because the vector space axioms need division to make coordinates work.

## Questions This Branch Answers

- Why is the codomain part of the function rather than an afterthought?
- What exactly does a field give you that a ring does not, and where does linear algebra need it?
- When is an equivalence relation the right tool, and what does the quotient it induces represent?

## Scope

Sets and their operations, functions with explicit domain and codomain, image and preimage, injectivity, surjectivity, bijectivity, composition, inverses, equivalence relations and classes, partitions, basic cardinality, what an algebraic structure is, groups, fields, and why the scalars in a vector space must form a field.

## Out of Scope

Category theory, universal properties, ring and module theory beyond the sentence needed to place fields, and the set-theoretic foundations of infinity. Category theory and type theory belong to a possible Mathematics Atlas IV.

## Dependencies

Mathematical language, notation and proof. It feeds directly into vector spaces, where the axioms are field axioms plus compatibility conditions. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `sets-operations-and-the-notation-you-will-reuse` — Union, intersection, complement, product, and the indexing notation that the rest of the atlas assumes.
- `a-function-is-not-a-formula` — Domain and codomain are part of the object; changing them changes the function, with consequences for kernel and image.
- `image-preimage-and-why-both-matter` — The preimage is the tool that defines kernels; the image is the tool that defines rank.
- `injective-surjective-bijective` — Three independent properties, their negations, and how each one is proved.
- `composition-inverses-and-when-an-inverse-exists` — Left inverses, right inverses, two-sided inverses, and why linear algebra cares about the difference.
- `equivalence-relations-and-quotients` — Same object, many representatives. The idea that later makes similarity classes and quotient spaces readable.
- `what-an-algebraic-structure-is` — A set, operations, and laws. How to read an axiom list without being intimidated by it.
- `fields-and-why-scalars-need-division` — The field axioms, the failure of the integers as scalars, and where division actually enters linear algebra.

## Spectra Milestone

Spectra v0. The field abstraction, an exact rational implementation and a floating-point implementation, both satisfying the same interface and both tested against the same laws.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| A function has a two-sided inverse if and only if it is a bijection | `proved` | Both directions proved directly; this is the template for the invertibility results that follow. |
| The composition of injections is an injection, and of surjections a surjection | `proved` | Short direct proofs used as first exercises in the atlas's proof discipline. |
| An equivalence relation on a set induces a partition, and conversely | `proved` | Proved in both directions; the machinery reappears for similarity classes. |
| Every field has no zero divisors | `proved` | Direct from the existence of multiplicative inverses; explains why elimination can divide by a pivot. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Field laws hold exactly over the rational implementation and are checked by property tests.
- Floating-point arithmetic satisfies the field laws only approximately, and the atlas records which law fails first and by how much.
- Composition of maps is associative, and the implementation is tested for it rather than assumed.

## Numerical Failure Modes

Floating point is not a field. Addition is not associative, multiplication does not distribute exactly over addition, and there is no exact multiplicative inverse for most elements. This branch is where that fact is first measured rather than merely stated.

## Misconceptions Addressed

- "A function is its formula." Two functions with the same formula and different codomains are different functions, and surjectivity depends on the codomain.
- "`double` is a field, near enough." It is not, and the atlas measures the gap instead of waving at it.
- "Bijective means invertible in code." Invertible as a mathematical function says nothing about numerical invertibility.

## Primary Sources

- Richard Hammack, *Book of Proof*, 3rd edition, chapters on sets, functions and relations — Primary source for the function and relation material.
- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, Springer, 2024, chapter 1 — Primary source for the field prerequisites stated exactly as linear algebra needs them.
- Kenneth Hoffman and Ray Kunze, *Linear Algebra*, 2nd edition, chapter 1 — Used for additional rigour on fields and for a second notational convention to compare against.

**Connects to:** [[linear-algebra/mathematical-language-notation-and-proof/index|Mathematical Language, Notation & Proof]] · [[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectors, Vector Spaces & Axioms]] · [[linear-algebra/spectra-roadmap|Spectra]]
