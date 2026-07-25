---
title: Must Know
description: The ten ideas without which nothing else in this atlas holds together.
tags: [linear-algebra, orientation]
order: 2
updated: 2026-07-24
featured: false
draft: false
---

# Must Know

Ten ideas. If any one of them is missing, nothing built on top of it will hold. This page is a short, honest map, not a summary of the atlas.

## 1. A vector is an element of a space, not a list of numbers

The eight axioms say what addition and scalar multiplication must satisfy. Anything satisfying them is a vector space, and every theorem in this atlas applies to it: $\mathbb{R}^n$, polynomials, real-valued functions, matrices, infinite sequences. The list of numbers appears only after a basis is chosen, and it changes when the basis changes while the vector does not.

## 2. A basis is a choice, and dimension is a theorem

A basis is a set that spans the space with nothing redundant. That every basis of the same space has the same size is a theorem, not an observation, and it is what makes dimension well defined. The standard basis is convenient, not privileged.

## 3. Coordinates are a description, not the object

Fix a basis $B$ and a vector $v$ acquires a coordinate list $[v]_B$. Fix a different basis and it acquires a different one. Confusing the description with the object is the root of most confusion in the subject, and it is why change of basis is the most underrated idea here.

## 4. A matrix is a linear map written in a chosen basis

Linearity is a severe restriction: it forces the map to be determined entirely by what it does to a basis. Write those images as columns and you have the matrix $[T]_B$. Without a declared basis the grid of numbers means nothing.

## 5. Matrix multiplication is composition

Apply one map, then another. Ask which matrix represents the result. The row-times-column formula falls out of that question, which is also why the product is associative, why it does not commute, and why the association order changes the operation count and not the answer.

## 6. The determinant is oriented volume

Push the unit cube through the map and measure what comes out, sign included. That is the determinant. Multiplicativity becomes obvious, a zero determinant becomes the collapse of a dimension, and cofactor expansion becomes a consequence rather than a definition. It is not a measure of how invertible a matrix is; that is the condition number.

## 7. Rank is how many directions actually survive

A map splits its domain into what survives and what is annihilated, and its codomain into what is reachable and what is not. Rank counts the surviving directions, $\operatorname{rank} + \operatorname{nullity} = n$ always, and the four subspaces are the complete structural description of the map.

## 8. An inner product is what gives you geometry

Length, angle, orthogonality and projection do not exist in a bare vector space. An inner product adds them. Cauchy-Schwarz is what makes the cosine legal, and cosine similarity in a retrieval system is that inner product on normalized vectors and nothing more.

## 9. Eigenvectors are the directions a map leaves alone, and the SVD generalizes that to every matrix

On an eigenvector the map is just multiplication by a number. Symmetric matrices always have an orthonormal eigenbasis — that is the spectral theorem, and covariance, Gram, Hessian and Laplacian matrices are all symmetric. The singular value decomposition extends the idea to every matrix, square or not, invertible or not:

<!-- math-alt: A equals U times Sigma times V transpose, a rotation then an axis-aligned scaling then another rotation -->
$$A = U \Sigma V^{\top}$$

which is a rotation, an axis-aligned scaling, and another rotation. Numerical rank, the pseudoinverse, the condition number, optimal low-rank approximation and PCA all come out of that one factorization.

## 10. Floating point is not the real numbers, and the gap is measurable

Exact identities become approximations. $Q^{\top}Q = I$ becomes $\lVert Q^{\top}Q - I \rVert \le \text{tol}$, and the size of that tolerance depends on the algorithm and on the condition number $\kappa(A) = \sigma_{\max}/\sigma_{\min}$. A small residual proves backward stability, not accuracy. Double precision gives roughly sixteen digits, and a condition number of $10^{12}$ leaves four.

Never compare floats for equality. Every numerical claim declares a norm, a tolerance and a justification.

**Connects to:** [[linear-algebra/start-here|Start Here]] · [[linear-algebra/misconception-registry|Misconception Registry]] · [[linear-algebra/notation-registry|Notation Registry]]
