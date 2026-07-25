---
title: Notation Registry
description: Every symbol used in this atlas, declared once, with the divergences from Axler, Strang and Trefethen recorded.
tags: [linear-algebra, orientation, registry]
order: 3
updated: 2026-07-24
featured: false
draft: false
---

# Notation Registry

Every symbol used anywhere in this atlas is declared here and again at its first appearance in a note. Nothing is assumed to have been seen before.

Where this atlas diverges from a primary source, the divergence is recorded at the bottom of this page rather than left for the reader to discover.

## Conventions chosen

- **Vectors are columns.** A vector in $\mathbb{R}^n$ is an $n \times 1$ column. This is a choice, not a fact; Strang and Trefethen use it, and some texts do not.
- **Composition reads right to left.** $(T \circ S)(x) = T(S(x))$, so $[T \circ S] = [T][S]$. This is a convention, and the atlas states it wherever the opposite would also make sense.
- **Indices start at one in mathematical text and at zero in code.** The atlas never silently mixes them.
- **The field is $\mathbb{R}$ unless stated.** Where a result needs $\mathbb{C}$, the requirement is stated explicitly.

## Sets and logic

| Symbol | Reads as | Introduced in |
|---|---|---|
| $x \in S$ | `x` is an element of `S` | Language and proof |
| $S \subseteq T$ | `S` is a subset of `T` | Language and proof |
| $\forall x \in S$ | for every `x` in `S` | Language and proof |
| $\exists x \in S$ | there exists an `x` in `S` | Language and proof |
| $P \implies Q$ | `P` implies `Q` | Language and proof |
| $P \iff Q$ | `P` if and only if `Q` | Language and proof |
| $\emptyset$ | the empty set | Sets and structure |
| $f : V \to W$ | `f` maps from `V` to `W` | Sets and structure |
| $x \mapsto y$ | `x` is sent to `y` | Sets and structure |

## Scalars, fields and spaces

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | naturals, integers, rationals, reals, complexes | Sets and structure |
| $\mathbb{F}$ | an arbitrary field of scalars | Sets and structure |
| $V, W$ | vector spaces | Vector spaces |
| $U \subseteq V$ | `U` is a subspace of `V` | Vector spaces |
| $V \oplus W$ | direct sum | Vector spaces |
| $\mathcal{P}_n$ | polynomials of degree at most `n` | Vector spaces |

## Vectors, bases and coordinates

| Symbol | Reads as | Introduced in |
|---|---|---|
| $v, w, x, b$ | vectors, always columns | Vector spaces |
| $0$ | the zero vector, distinguished from the scalar zero by context and stated when ambiguous | Vector spaces |
| $e_1, \dots, e_n$ | the standard basis, a convention rather than a privileged object | Basis and dimension |
| $B = (b_1, \dots, b_n)$ | an ordered basis | Basis and dimension |
| $\operatorname{span}(S)$ | the span of `S` | Basis and dimension |
| $\dim V$ | the dimension of `V` | Basis and dimension |
| $[v]_B$ | the coordinate vector of `v` relative to `B` | Change of basis |
| $P_{C \leftarrow B}$ | the change-of-basis matrix from `B` to `C` | Change of basis |

## Maps and matrices

| Symbol | Reads as | Introduced in |
|---|---|---|
| $T, S$ | linear maps | Linear maps |
| $[T]_B$ | the matrix of `T` in basis `B`; a matrix without a declared basis is rejected | Linear maps |
| $A, B, Q, R, L, U, P$ | matrices | Linear maps |
| $A^{\top}$ | transpose | Matrix algebra |
| $A^{*}$ | conjugate transpose, used only where $\mathbb{C}$ is in play | Matrix algebra |
| $A^{-1}$ | inverse, when it exists | Matrix algebra |
| $A^{+}$ | Moore-Penrose pseudoinverse | SVD |
| $I$ or $I_n$ | the identity | Matrix algebra |
| $\ker T$ | kernel, the preimage of the zero vector | Linear maps |
| $\operatorname{im} T$ | image | Linear maps |
| $\operatorname{rank} A$ | rank | Rank and subspaces |
| $\operatorname{nullity} A$ | nullity | Rank and subspaces |
| $C(A), R(A), N(A), N(A^{\top})$ | column space, row space, nullspace, left nullspace | Rank and subspaces |
| $\det A$ | determinant | Determinants |
| $\operatorname{tr} A$ | trace | Eigenvalues |
| $A \sim B$ | `A` is similar to `B` | Change of basis |

## Inner products, norms and geometry

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\langle u, v \rangle$ | the inner product of `u` and `v` | Inner products |
| $u \cdot v$ | the dot product, the standard inner product on $\mathbb{R}^n$ | Inner products |
| $\lVert v \rVert$ | the norm of `v`; the 2-norm unless subscripted | Inner products |
| $\lVert v \rVert_1, \lVert v \rVert_2, \lVert v \rVert_\infty$ | the L1, L2 and L-infinity norms | Inner products |
| $\lVert A \rVert_F$ | Frobenius norm | Inner products |
| $\lVert A \rVert_2$ | induced 2-norm, equal to $\sigma_{\max}$ | Numerical |
| $u \perp v$ | `u` is orthogonal to `v` | Inner products |
| $U^{\perp}$ | orthogonal complement of `U` | Inner products |
| $\operatorname{proj}_U v$ | the orthogonal projection of `v` onto `U` | Projections |
| $\cos\theta$ | cosine similarity when applied to normalized vectors | Inner products |

## Spectra and numerics

| Symbol | Reads as | Introduced in |
|---|---|---|
| $\lambda$ | eigenvalue | Eigenvalues |
| $\Lambda$ | diagonal matrix of eigenvalues | Diagonalization |
| $\sigma_1 \ge \dots \ge \sigma_r > 0$ | singular values, ordered | SVD |
| $\Sigma$ | diagonal matrix of singular values | SVD |
| $A = U\Sigma V^{\top}$ | the singular value decomposition | SVD |
| $A_k$ | the best rank-`k` approximation | Low-rank |
| $\kappa(A)$ | condition number; $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$ | Numerical |
| $\varepsilon$ | machine epsilon, $2^{-52} \approx 2.22 \times 10^{-16}$ in binary64 | Numerical |
| $\text{tol}$ | a declared tolerance, always accompanied by a norm and a justification | Numerical |
| $\approx$ | approximately equal, only used where a tolerance has been declared | Numerical |
| $\hat{x}$ | a computed quantity, as opposed to the exact $x$ | Numerical |

## Declared divergences from the primary sources

- **Axler** develops linear algebra without determinants and introduces them late. This atlas keeps that ordering but treats the determinant as oriented volume, which is closer to Strang. Both origins are cited where the two treatments differ.
- **Strang** writes $A = LU$ and emphasizes the column picture; **Trefethen and Bau** write algorithms in a form closer to what a library implements. Where the two notations conflict, this atlas uses Trefethen and Bau for anything numerical and Strang for anything geometric, and says which is in force.
- **Trefethen and Bau** use $m \times n$ with $m \ge n$ throughout for least squares. This atlas follows that convention in the projection and QR material and states it there.
- Some texts define the inner product as linear in the second argument. This atlas is linear in the first, which matters only in the complex case, and the choice is restated wherever $\mathbb{C}$ appears.

**Connects to:** [[linear-algebra/must-know|Must Know]] · [[linear-algebra/theorem-registry|Theorem Registry]] · [[linear-algebra/start-here|Start Here]]
