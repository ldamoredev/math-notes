---
title: Numerical Linear Algebra, Stability & Verification
description: Machine epsilon, forward and backward error, catastrophic cancellation, matrix norms, condition number, algorithm stability, pathological matrices, declared tolerances, and executable verification.
tags: [linear-algebra, always-on, branch-index]
order: 37
updated: 2026-07-24
featured: false
draft: false
---

# Numerical Linear Algebra, Stability & Verification

## Introduction

In exact arithmetic the identities of this atlas are true without qualification. In floating point they are approximations whose quality depends on the algorithm and on the conditioning of the input. This branch is always active because every other branch has a numerical shadow.

## Why It Matters

The gap between the mathematics and the computation is where production systems fail. A result that is correct in theory and wrong in practice is worse than no result, because it looks like an answer. This branch supplies the vocabulary and the measurements that keep the two apart.

## Mental Model

Conditioning is a property of the problem: how much the answer moves when the input moves. Stability is a property of the algorithm: how much extra error it introduces. Forward error is what you got wrong; backward error is the nearby problem you actually solved.

## Questions This Branch Answers

- How do you choose a tolerance, and how do you justify the choice rather than tuning it until the test passes?
- What does a small residual prove, and what does it not prove?
- Which of this atlas's exact identities fails first as conditioning grows, and by how much?

## Scope

Floating point and machine epsilon with representation delegated to Low-Level Atlas I, absolute and relative error, forward and backward error analysis, catastrophic cancellation, matrix norms and induced norms, the condition number and its estimation, algorithm stability, pathological matrices including Hilbert and Vandermonde, choosing and justifying tolerances, property-based testing of mathematical properties, differential verification against LAPACK, formal proof with Lean 4, reproducibility, and reporting.

## Out of Scope

The bit-level layout of IEEE 754, which belongs to Low-Level Atlas I and is linked rather than restated; the design of decimal arithmetic for money, which belongs to the Payments Atlas and appears here only as a deliberate contrast; and advanced numerical analysis beyond linear algebra.

## Dependencies

Every branch. This one is always active and applies retroactively from Spectra v0.

## Candidate Note Roadmap

Planned atomic notes. These are roadmap entries, not files: nothing is written until it can be written properly.

- `floating-point-is-not-the-real-numbers` — The gap stated precisely, with representation delegated to Low-Level Atlas I and error propagation kept here.
- `machine-epsilon-and-what-it-bounds` — The definition, the value in double precision, and exactly which error it bounds.
- `absolute-relative-forward-and-backward-error` — Four measurements, kept distinct, with the case where each is the right one to report.
- `catastrophic-cancellation` — Subtracting nearly equal quantities, with a worked example that loses every significant digit.
- `matrix-norms-and-induced-norms` — The norms that measure operators rather than vectors, and what each one bounds.
- `the-condition-number` — The definition, the geometric reading, and the rule of thumb for digits lost.
- `stability-of-an-algorithm` — The definition of backward stability, and why it is the property a library can promise.
- `pathological-matrices` — Hilbert and Vandermonde, and what makes each one hard, measured on a family of sizes.
- `choosing-and-justifying-a-tolerance` — The project tolerance policy, derived rather than chosen, and the rule that a tolerance is never widened to make a test pass.
- `verification-property-tests-oracles-and-lean` — The verification stack: property tests, differential comparison against LAPACK, and a small set of Lean 4 proofs.

## Spectra Milestone

Spectra v8 and v16. The numerical kernel at v8, applied retroactively from v0; the full verification harness, the executable invariant registry and the Lean 4 fragment at v16.

## Key Theorems

Every statement carries a proof status. `proved` means the proof is written out here; `cited` means it is used with an exact primary-source reference; `deferred` means the proof is genuinely beyond the level at which the result first appears, and the atlas says so instead of pretending.

| Statement | Status | Note |
|---|---|---|
| The condition number bounds the relative forward error in terms of the relative backward error | `proved` | Proved for the linear system case; this inequality is the reason conditioning is the number that matters. |
| Triangular substitution is backward stable | `cited` | Cited to Higham, chapter 8. The full analysis is long and the atlas does not pretend to have given it. |
| Householder QR is backward stable | `cited` | Cited to Higham, chapter 19, with the constant stated. |
| Classical Gram-Schmidt loses orthogonality proportionally to the square of the condition number | `cited` | Cited, and independently measured at Spectra v6 so the reader sees the bound and the measurement together. |

## Initial Invariants

Executable claims. Each one becomes a property test in Spectra, and each numerical one declares a norm and a tolerance.

- No test compares floating-point values for exact equality.
- Every numerical comparison declares a tolerance, the norm used, and a justification in terms of machine epsilon and the condition number.
- Every reported error is accompanied by the condition number of the input that produced it.
- Every experiment is reproducible from a stated seed.
- A tolerance is never widened to make a failing test pass; a failing invariant is investigated.

## Numerical Failure Modes

This branch is the catalogue: cancellation, overflow and underflow, loss of orthogonality, squared conditioning from the normal equations and from forming A transpose A, rank misdetection from an unstated threshold, sensitivity of eigenvalues near defectiveness, and definiteness decided on the wrong side of the rounding boundary.

## Misconceptions Addressed

- "Double precision is enough, so this does not apply to me." Sixteen digits and a condition number of ten to the twelfth leaves four.
- "A small residual means an accurate answer." It means backward stability; forward error also needs the condition number.
- "The library is correct, so my result is correct." A backward-stable library solves a nearby problem exactly, and how near is your responsibility to know.
- "Tolerances are arbitrary anyway." A tolerance derived from machine epsilon and conditioning is not arbitrary, and one tuned until the test passes is not a tolerance.

## Primary Sources

- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2nd edition, SIAM, 2002 — Primary source for the whole branch, cited by chapter for each stability result.
- Lloyd N. Trefethen and David Bau III, *Numerical Linear Algebra*, lectures 12 to 15 — Primary source for conditioning, stability and backward error analysis.
- IEEE Standard 754-2019 for Floating-Point Arithmetic — Primary source for the arithmetic model; the bit layout belongs to Low-Level Atlas I.
- David Goldberg, "What Every Computer Scientist Should Know About Floating-Point Arithmetic", ACM Computing Surveys, 1991 — Primary source for the engineering reading of floating-point error.
- LAPACK and BLAS documentation — Used as the differential-verification oracle and as a case study of real implementation, always declared as such.

**Connects to:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Linear Systems, Elimination & Factorization]] · [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Singular Value Decomposition & Low-Rank Structure]] · [[linear-algebra/spectra-roadmap|Spectra]]
