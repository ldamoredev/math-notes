---
title: Embeddings, Similarity & Semantic Geometry
description: An embedding as a purely geometric object: cosine versus inner product versus Euclidean distance, normalization, anisotropy, dimensionality reduction, exact versus approximate search, and recall.
tags: [linear-algebra, applied, branch-index]
order: 36
updated: 2026-07-24
featured: false
draft: false
---

# Embeddings, Similarity & Semantic Geometry

## Introduction

An embedding is a point in a vector space. Everything a retrieval system does with it — scoring, ranking, indexing, reducing — is linear algebra, and this branch treats it as exactly that and nothing more.

## Why It Matters

This branch closes the arc that started the atlas. The observation that related concepts land near each other in an embedding space is the reason this repository exists, and the goal is to be able to rebuild that machinery from the axioms without importing a single library.

## Mental Model

Vectors in a high-dimensional space with an inner product. Similarity is an angle or an inner product. Retrieval is finding the nearest points. The geometry is entirely ordinary; what is not ordinary is where the points came from, and that part belongs to the AI Atlas.

## Questions This Branch Answers

- When do cosine similarity, inner product and Euclidean distance give the same ranking, and when do they diverge?
- How much retrieval quality does dimensionality reduction actually cost, measured rather than guessed?
- Which part of "related concepts land near each other" is geometry and which part is training?

## Scope

An embedding as a purely geometric object, cosine similarity versus inner product versus Euclidean distance, the effect of normalization, anisotropy of embedding spaces, dimensionality reduction through the SVD and its cost in retrieval quality, exact brute-force search, approximate indexes built from random projection or clustering, recall at k measured against exact search, and the honest account of what the geometry does and does not explain.

## Out of Scope

How embedding models are trained, contrastive objectives, tokenization, transformer architecture, fine-tuning, and any evaluation of a model rather than of a geometry. All of that belongs to the AI Atlas, which is linked rather than duplicated.

## Dependencies

Inner products and orthogonality, the SVD, and high-dimensional geometry. It is the terminal application branch of the atlas. Everything here is also read through [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|the always-active numerical branch]].

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `an-embedding-is-a-point-in-a-vector-space` — The object stripped of its machine-learning context and treated as geometry.
- `cosine-inner-product-and-euclidean-distance` — Three scores, the exact conditions under which they agree, and the proof of the equivalence on the unit sphere.
- `what-normalization-changes` — Which geometry you are working in before and after, and what the choice costs.
- `anisotropy-and-why-the-space-is-not-uniform` — Measured directional bias in embedding spaces, stated as an observed property with its source.
- `dimensionality-reduction-and-its-price` — Truncated SVD applied to embeddings, with recall measured against the uncompressed baseline.
- `exact-search-is-a-matrix-product` — Brute-force retrieval written as a single matrix-vector product, with its cost and its accuracy.
- `approximate-indexes-from-random-projection` — An index built from the projection machinery of the previous branch, and the recall it sacrifices.
- `recall-at-k-and-the-speed-quality-trade-off` — The measurement protocol, and why a speedup reported without a recall number is not a result.
- `what-geometry-explains-and-what-it-does-not` — The honest boundary: geometry is the language in which trained structure can be expressed and measured, not the thing that put the structure there.

## Spectra Milestone

Spectra v14. A retrieval engine with zero linear-algebra dependencies: storage, normalization, scoring, exact search, SVD reduction, an approximate index and a recall harness. Synthetic embeddings with known structure, or pre-computed fixtures with a declared origin and licence.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| On unit vectors, cosine similarity and Euclidean distance induce the same ranking | `proved` | A two-line proof, and the reason normalization is a modelling decision rather than a formatting step. |
| The best rank-k approximation of an embedding matrix is its truncated SVD | `proved` | Eckart-Young applied here; the retrieval-quality consequence is measured, not derived. |
| Random projection preserves pairwise distances within a stated distortion | `cited` | Johnson-Lindenstrauss carried over from the previous branch with the same deferral. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- Recall at k is always measured against exact brute-force search on the same data and seed.
- Normalized vectors have unit norm within a declared tolerance, and the tolerance is stated.
- Cosine ranking and Euclidean ranking agree on normalized vectors, verified as a property test.
- Any reported speedup is accompanied by the recall it cost.

## Numerical Failure Modes

Cosine similarity between nearly identical vectors is a difference of nearly equal quantities and loses precision exactly where the ranking is tightest. Normalizing a vector whose norm is near the underflow threshold produces garbage. Both cases get explicit handling and an explicit test.

## Misconceptions Addressed

- "The geometry discovers meaning." Training put the structure there; linear algebra is the language in which it can be expressed and measured.
- "Vector arithmetic on concepts works reliably." It works sometimes, under conditions, and the atlas states the conditions rather than repeating the famous example.
- "Cosine similarity is a different metric from Euclidean distance." On normalized vectors they rank identically, and the proof is three lines.
- "Reducing dimensions is free if the error is small." A small reconstruction error can still reorder the top results, and only a recall measurement settles it.

## Primary Sources

- Stephen Boyd and Lieven Vandenberghe, *Introduction to Applied Linear Algebra*, Cambridge, 2018 — Primary source for the applied linear algebra of similarity and least squares.
- Avrim Blum, John Hopcroft and Ravindran Kannan, *Foundations of Data Science*, chapter 2 — Primary source for the high-dimensional behaviour underlying retrieval.
- Approximate nearest neighbour literature, cited per claim — Used only for application context. No statement about the geometry rests on it.
- AI Atlas, https://ldamoredev.github.io/ai-notes — Where the model side of embeddings lives. Linked, never duplicated.

**Connects to:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|High-Dimensional Geometry & the Failure of Intuition]] · [[linear-algebra/inner-products-norms-and-orthogonality/index|Inner Products, Norms & Orthogonality]] · [[linear-algebra/spectra-roadmap|Spectra]]
