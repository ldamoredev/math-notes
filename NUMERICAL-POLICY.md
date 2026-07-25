# Numerical Policy

This document fixes, once and for the whole atlas, the reference epsilon, the default norms, how a tolerance is derived, how a tolerance is justified, and how an observed error is reported. Every numerical claim anywhere in the atlas or in Spectra obeys it.

The policy exists because of one fact: **in exact algebra the identities of this atlas are true without qualification, and in floating point they are approximations whose quality depends on the algorithm and on the conditioning of the input.** Collapsing those two statements into one is the most common source of numerical bugs that look like correct code.

## 1. Reference arithmetic

- The reference format is IEEE 754 **binary64** (`double`, TypeScript `number`).
- Unit roundoff: `u = 2^-53 ≈ 1.11e-16`.
- Machine epsilon as reported by `Number.EPSILON` and `sys.float_info.epsilon`: `ε = 2^-52 ≈ 2.22e-16`. **This atlas uses `ε = 2^-52` in all tolerance formulas**, and says so at every use, because the two conventions differ by a factor of two and mixing them silently is a real source of confusion.
- Exact comparisons are performed only over the rational implementation, never over `double`.
- The bit-level layout of binary64 belongs to Low-Level Atlas I. This atlas owns what happens to the error afterwards.

## 2. Default norms

Unless a page states otherwise:

| Object | Default norm | Written |
|---|---|---|
| Vector | Euclidean | `‖v‖₂` |
| Matrix, structural claims | Frobenius | `‖A‖_F` |
| Matrix, conditioning and stability claims | induced 2-norm | `‖A‖₂ = σ_max` |
| Residual of a linear solve | Euclidean, relative | `‖Ax̂ − b‖₂ / (‖A‖₂‖x̂‖₂)` |

A claim that names no norm is incomplete and is treated as a defect.

## 3. Tolerance derivation

A tolerance is derived, not chosen. The three permitted derivations:

**Structural identity from an orthogonal factorization.** For claims of the form `‖QᵀQ − I‖_F ≤ tol`:

```text
tol = c · ε · n
```

where `n` is the dimension and `c` is a small algorithm-dependent constant declared with the claim. Householder QR and modified Gram-Schmidt declare different constants, and classical Gram-Schmidt declares a bound that also carries `κ(A)`.

**Reconstruction identity from a factorization.** For claims of the form `‖A − UΣVᵀ‖_F ≤ tol` or `‖PA − LU‖_F ≤ tol`:

```text
tol = c · ε · n · ‖A‖_F
```

The scale factor `‖A‖_F` is mandatory: an absolute tolerance on a matrix whose entries are of order `10^6` is meaningless.

**Forward-error claim.** For claims about a computed solution:

```text
relative forward error ≲ κ(A) · (backward error)
```

The tolerance is derived from `κ(A)` and the algorithm's declared backward stability constant. This is the derivation that makes the number of surviving digits predictable: roughly `16 − log₁₀ κ(A)` in binary64.

**Numerical rank** is never a derived tolerance. It is a modelling decision. The threshold is a required argument, and the returned rank is always reported together with the threshold that produced it. The conventional default, stated whenever used, is `tol = max(m, n) · ε · σ_max`.

## 4. Justification requirement

Every numerical comparison in the atlas or in Spectra states, in the same place:

1. the tolerance,
2. the norm,
3. the derivation above that produced it, with `n`, `κ` and `c` instantiated.

A comparison missing any of the three is rejected in review.

## 5. The rule about failing tests

**A tolerance is never widened to make a failing test pass.**

If an invariant fails, one of these is true, and the investigation must say which:

- the implementation is wrong,
- the derivation that produced the tolerance is wrong,
- the input is worse conditioned than the claim assumed, and the claim needs its hypothesis stated,
- the invariant itself is false as stated.

Widening the number until the bar turns green destroys the only signal the harness produces.

## 6. Reporting an observed error

Every reported error carries its context:

```text
claim
norm
declared tolerance      (with the derivation and the instantiated constants)
observed error
condition number of the input
matrix size
seed
algorithm and variant
```

A single number without that context is not a measurement. It is an anecdote.

## 7. Forbidden constructions

- Exact equality between floating-point values, in any language, in any example.
- `assert(x === y)` or `toBe(0)` on a computed floating-point quantity.
- A tolerance literal with no derivation next to it.
- An absolute tolerance on a quantity whose scale is not fixed.
- Reporting a residual as evidence of accuracy without also reporting the condition number.
- Reporting an approximate-search speedup without the recall it cost.
- Using a computed determinant as a singularity test.
- Forming `AᵀA` explicitly when a factorization of `A` would do, unless the point of the experiment is to measure the damage.

## 8. Reproducibility

Every experiment and every lab declares a fixed seed, the generator used, the matrix family and its size range, and the exact library versions of any oracle. An experiment that cannot be re-run to the same numbers is not evidence.

## 9. Oracles

NumPy, SciPy and LAPACK are differential-verification oracles and case studies of real implementation. They are never an explanation. When Spectra is compared against an oracle, the comparison declares the oracle's version, the tolerance, the norm and the derivation, exactly like any other numerical claim.

See [INVARIANT-REGISTRY.md](INVARIANT-REGISTRY.md), [THEOREM-REGISTRY.md](THEOREM-REGISTRY.md) and [AGENTS.md](AGENTS.md).
