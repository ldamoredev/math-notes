---
title: Start Here
description: How to read this atlas with no remembered mathematics and full programming expertise.
tags: [linear-algebra, orientation]
order: 1
updated: 2026-07-24
featured: true
draft: false
---

# Start Here

## What this atlas is

A rebuild of linear algebra from the axioms, written for someone who is an expert programmer and remembers no mathematics. Both halves of that sentence are load-bearing.

**Zero mathematics assumed.** Not "you probably remember derivatives". Not "you have seen matrices before". Every symbol is declared where it first appears, every definition arrives with the problem that forced it, and every theorem arrives with a proof or an explicit statement that the proof is deferred and to which source.

**Zero programming explained.** You will never be told what a type is, what recursion is, what a property test is, or why immutability matters. That knowledge is assumed completely and used constantly.

## Honest prerequisites

Arithmetic and willingness. That is the whole list.

You do not need calculus. You do not need to remember what you did in a university course ten years ago. If you can read `for all x in S, P(x)` after being shown once what it means, you can read this atlas. If you cannot yet, [[linear-algebra/mathematical-language-notation-and-proof/index|the first branch]] teaches exactly that before anything else happens.

## What triggered this

Building a retrieval system and understanding embeddings properly. Watching related concepts land near each other in a vector space, and realizing that the geometry underneath was a black box. An engineer who takes AI systems from demo to production cannot afford a black box there.

This atlas exists to remove it. The end point is [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|a semantic retrieval engine]] rebuilt from the vector space axioms without importing a single library.

## The two corrections that matter most

**A vector is not a list of numbers.** The list is what you get after choosing a basis. Change the basis and the list changes while the vector does not. Polynomials, functions and matrices are vectors too, and every theorem here applies to them.

**A matrix is not a table of numbers.** It is the representation of a linear map in a chosen basis. The columns are the images of the basis vectors. Without a declared basis, $[T]_B$ is meaningless, and Spectra rejects any matrix that arrives without one.

## How the atlas is built

Eight phases, eighteen branches. The order is a dependency order, not a difficulty order:

```text
mathematical language and proof
    ↓
vector spaces and axioms
    ↓
basis, coordinates and change of basis
    ↓
linear maps as matrices
    ↓
elimination and solving
    ↓
rank, subspaces and structure
    ↓
determinant as volume
    ↓
inner products and orthogonality
    ↓
projection and least squares
    ↓
high-dimensional geometry
    ↓
eigenvalues and the spectral theorem
    ↓
singular value decomposition
    ↓
low-rank approximation and embeddings
    ↓
numerical reality and verification
```

One branch, [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|numerical linear algebra, stability and verification]], is always active. It applies to every other branch from the first milestone onward.

## How to read a page

Every branch index declares the same things: what it introduces, why it matters, the mental model, the questions it answers, what is in scope, what is deliberately out of scope, what it depends on, its candidate notes, the Spectra milestone it feeds, its key theorems with proof statuses, its invariants, its numerical failure modes, the misconceptions it dismantles, and its primary sources.

Note types are distinguished, and each has a fixed shape: concept, definition, theorem, proof technique, geometric intuition, computation, numerical lab, misconception, bridge, and application.

## How to read a definition

Slowly, and as a contract. Ask: what is being named? What is quantified, and in which order? What is fixed and what is free? What would break if a condition were removed? The first note of the first branch is exactly this, worked through.

## How to read a proof

A proof is not ceremony. It is the explanation, compressed. Read it once for the shape of the argument, once for the step you did not believe, and once to see which hypothesis each step actually used. If you can say which hypothesis would break the argument if removed, you have read it.

## What Spectra is and how to use it

[[linear-algebra/spectra-roadmap|Spectra]] is a linear algebra engine built from scratch in TypeScript across seventeen milestones, from the eight axioms to a working retrieval engine. It has no linear-algebra dependencies. NumPy and LAPACK appear only as differential-verification oracles, always declared as such.

The method is: **prove it, build it, break it.** Prove the theorem. Implement it from the definitions. Then find the input where floating point breaks the identity, and explain why.

## How to read a tolerance

In exact algebra, $Q^{\top}Q = I$ is an identity. In floating point, $\lVert Q^{\top}Q - I \rVert$ is a small non-zero number whose size depends on the algorithm and on the conditioning of the input.

This atlas never collapses one into the other. Every numerical comparison declares three things: the tolerance, the norm used, and the justification in terms of machine epsilon $\varepsilon$ and the condition number. A comparison without all three is not accepted, and a tolerance is never widened to make a failing test pass.

## What belongs here and what does not

**Here:** linear algebra, geometry, spectral theory, numerical linear algebra, mathematical language and proof.

**Not here:** machine learning of any kind. No training loops, no backpropagation, no model architectures, no transformers. Embeddings appear as the culminating application of geometry, and the model side is linked to the AI Atlas rather than duplicated.

**Deliberately deferred to later atlases in this series:**

- `math-notes-ii` — analysis, calculus and optimization. Limits, the derivative as the best linear approximation, integration, gradients, Jacobians, Hessians, convex optimization.
- `math-notes-iii` — probability, statistics and information. Probability spaces, random variables, concentration, inference, entropy.
- `math-notes-iv` — possibly discrete mathematics, logic and type theory.

Where a topic belongs to one of those, this atlas says so out loud instead of half-covering it.

## Six ways in

- **Absolute Rebuild** — proof → sets → vector spaces → basis → linear maps
- **Geometric Core** — transformations → subspaces → determinant → orthogonality → projection
- **Spectral Path** — eigenvalues → diagonalization → spectral theorem → SVD → low-rank
- **Embeddings and Retrieval** — inner products → cosine similarity → high-dimensional geometry → SVD → semantic search
- **Numerical Engineering** — floating point → conditioning → stability → tolerance → verification
- **Proof Practice** — statements → strategies → writing proofs → property tests → Lean

If you are rebuilding from nothing, take Absolute Rebuild in order and do not skip.

**Connects to:** [[linear-algebra/must-know|Must Know]] · [[linear-algebra/notation-registry|Notation Registry]] · [[linear-algebra/spectra-roadmap|Spectra]]
