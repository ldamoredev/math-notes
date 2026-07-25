---
title: Matrix Algebra, Composition & Inverses
description: Matrix multiplication derived from function composition rather than asserted as a rule, non-commutativity read geometrically, transpose, block structure, invertibility, and the real cost of a product.
tags: [linear-algebra, maps, branch-index]
order: 26
updated: 2026-07-24
featured: false
draft: false
---

# Matrix Algebra, Composition & Inverses

## Introduction

Matrix multiplication is not a rule to memorize. It is what you get when you ask which matrix represents the composition of two linear maps, and the strange row-times-column formula falls out of that question.

## Why It Matters

Every deep-learning stack, every graphics pipeline and every solver is a chain of composed linear maps. An engineer who knows why the product looks like that can reason about associativity, cost and ordering; an engineer who memorized it can only reproduce it.

## Mental Model

Apply one map, then another. The matrix of the result is the product. Non-commutativity is then obvious: rotating then shearing is not shearing then rotating, and you can draw the difference.

## Questions This Branch Answers

- Why does the product formula have that shape, and what would break if it had another?
- What does it mean geometrically that AB and BA are usually different?
- When does an inverse exist, and why is computing one almost always the wrong move?

## Scope

Matrix multiplication derived from composition, non-commutativity read geometrically, associativity and its proof, the identity, inverses and the conditions for existence, transpose and what it means, block matrices, and the cost of a product together with awareness of Strassen.

## Out of Scope

Fast matrix multiplication as a research area, cache-aware blocking and SIMD kernels, and BLAS implementation detail. Performance engineering of the kernel belongs to Low-Level Atlas I and the WebAssembly AI Atlas.

## Dependencies

Linear maps and their matrices. It is required for elimination, factorization and every algorithm afterwards. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `deriving-matrix-multiplication-from-composition` — The formula derived step by step from what composition must do to a basis vector.
- `why-ab-is-not-ba` — Non-commutativity as a geometric fact, with two operations you can see and one you can compute.
- `associativity-and-why-it-saves-work` — The proof, plus the practical consequence that the association order changes the operation count.
- `identity-inverse-and-invertibility-conditions` — Several equivalent characterizations of invertibility, gathered and proved.
- `the-transpose-and-what-it-means` — The transpose introduced through its defining inner-product property, not as a flip of indices.
- `block-matrices-as-structured-composition` — Blocks as maps between subspaces, and why the arithmetic still works.
- `the-cost-of-a-matrix-product` — The cubic count, measured rather than quoted, with Strassen noted and not implemented.
- `never-compute-an-inverse` — Why solving beats inverting, in accuracy and in cost, with the residual comparison to prove it.

## Spectra Milestone

Spectra v2. Composition of maps, the derived product, the same map in different bases, and the similarity relation implemented and tested.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| The matrix of a composition is the product of the matrices | `proved` | Derived rather than asserted; this derivation is the point of the branch. |
| Matrix multiplication is associative | `proved` | Proved through composition of functions, which makes it a one-line argument instead of an index calculation. |
| A square matrix has a two-sided inverse if and only if it is invertible as a map | `proved` | Connects the matrix statement back to the bijection result. |
| The transpose satisfies the inner-product adjoint property | `proved` | Stated and proved for the real case; the complex conjugate case is noted. |
| (AB) transpose equals B transpose times A transpose | `proved` | Proved from the adjoint property rather than by index manipulation. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- matrix(T composed with S) equals matrix(T) times matrix(S), exactly over the rationals.
- Matrix multiplication is associative to within a declared tolerance over floats, and the drift is reported.
- A times its inverse equals the identity within a tolerance justified by the condition number, never by exact equality.
- The same map in two bases yields similar matrices.

## Numerical Failure Modes

Floating-point matrix multiplication is not associative, and the discrepancy grows with the condition number and the dimension. Inverting a matrix and multiplying is measurably worse than solving, and Spectra measures both.

## Misconceptions Addressed

- "Matrix multiplication is row times column because that is the definition." It is that way because composition forces it.
- "A inverse times b is how you solve Ax = b." It is how you get a worse answer more slowly.
- "Transpose just flips the matrix." It flips the indices, but it means the adjoint, and that meaning is what survives a change of basis.

## Primary Sources

- Sheldon Axler, *Linear Algebra Done Right*, 4th edition, chapter 3 — Primary source for the composition-first derivation.
- Gene H. Golub and Charles F. Van Loan, *Matrix Computations*, 4th edition, Johns Hopkins, 2013, chapter 1 — Primary source for the computational structure and cost of matrix products.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 1 to 3 — Primary source for the column-space reading of the product.

**Connects to:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]] · [[linear-algebra/linear-maps-and-their-matrices/index|Linear Maps & Their Matrices]] · [[linear-algebra/spectra-roadmap|Spectra]]
