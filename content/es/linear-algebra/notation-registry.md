---
title: Registro de notación
description: Todo símbolo usado en este atlas, declarado una vez, con las divergencias respecto de Axler, Strang y Trefethen registradas.
tags: [linear-algebra, orientation, registry]
order: 3
updated: 2026-07-24
featured: false
draft: false
---

# Registro de notación

Todo símbolo usado en cualquier parte de este atlas se declara acá y otra vez en su primera aparición dentro de una nota. Nada se asume ya visto.

Donde este atlas diverge de una fuente primaria, la divergencia queda registrada al final de esta página en vez de dejarse para que la descubras.

## Convenciones elegidas

- **Los vectores son columnas.** Un vector de $\mathbb{R}^n$ es una columna $n \times 1$. Es una elección, no un hecho; Strang y Trefethen la usan, y algunos textos no.
- **La composición se lee de derecha a izquierda.** $(T \circ S)(x) = T(S(x))$, así que $[T \circ S] = [T][S]$. Es una convención, y el atlas la declara donde lo opuesto también tendría sentido.
- **Los índices empiezan en uno en el texto matemático y en cero en el código.** El atlas nunca los mezcla en silencio.
- **El campo es $\mathbb{R}$ salvo aclaración.** Donde un resultado necesita $\mathbb{C}$, el requisito se declara explícitamente.

## Conjuntos y lógica

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $x \in S$ | `x` pertenece a `S` | Lenguaje y demostración |
| $S \subseteq T$ | `S` es subconjunto de `T` | Lenguaje y demostración |
| $\forall x \in S$ | para todo `x` en `S` | Lenguaje y demostración |
| $\exists x \in S$ | existe un `x` en `S` | Lenguaje y demostración |
| $P \implies Q$ | `P` implica `Q` | Lenguaje y demostración |
| $P \iff Q$ | `P` si y solo si `Q` | Lenguaje y demostración |
| $\emptyset$ | el conjunto vacío | Conjuntos y estructura |
| $f : V \to W$ | `f` va de `V` a `W` | Conjuntos y estructura |
| $x \mapsto y$ | `x` se manda a `y` | Conjuntos y estructura |

## Escalares, campos y espacios

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\mathbb{N}, \mathbb{Z}, \mathbb{Q}, \mathbb{R}, \mathbb{C}$ | naturales, enteros, racionales, reales, complejos | Conjuntos y estructura |
| $\mathbb{F}$ | un campo arbitrario de escalares | Conjuntos y estructura |
| $V, W$ | espacios vectoriales | Espacios vectoriales |
| $U \subseteq V$ | `U` es subespacio de `V` | Espacios vectoriales |
| $V \oplus W$ | suma directa | Espacios vectoriales |
| $\mathcal{P}_n$ | polinomios de grado a lo sumo `n` | Espacios vectoriales |

## Vectores, bases y coordenadas

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $v, w, x, b$ | vectores, siempre columnas | Espacios vectoriales |
| $0$ | el vector cero, distinguido del escalar cero por contexto y aclarado cuando hay ambigüedad | Espacios vectoriales |
| $e_1, \dots, e_n$ | la base canónica, una convención y no un objeto privilegiado | Base y dimensión |
| $B = (b_1, \dots, b_n)$ | una base ordenada | Base y dimensión |
| $\operatorname{span}(S)$ | el span de `S` | Base y dimensión |
| $\dim V$ | la dimensión de `V` | Base y dimensión |
| $[v]_B$ | el vector de coordenadas de `v` respecto de `B` | Cambio de base |
| $P_{C \leftarrow B}$ | la matriz de cambio de base de `B` a `C` | Cambio de base |

## Transformaciones y matrices

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $T, S$ | transformaciones lineales | Transformaciones lineales |
| $[T]_B$ | la matriz de `T` en la base `B`; una matriz sin base declarada se rechaza | Transformaciones lineales |
| $A, B, Q, R, L, U, P$ | matrices | Transformaciones lineales |
| $A^{\top}$ | transpuesta | Álgebra de matrices |
| $A^{*}$ | transpuesta conjugada, usada solo donde interviene $\mathbb{C}$ | Álgebra de matrices |
| $A^{-1}$ | inversa, cuando existe | Álgebra de matrices |
| $A^{+}$ | pseudoinversa de Moore-Penrose | SVD |
| $I$ o $I_n$ | la identidad | Álgebra de matrices |
| $\ker T$ | núcleo, la preimagen del vector cero | Transformaciones lineales |
| $\operatorname{im} T$ | imagen | Transformaciones lineales |
| $\operatorname{rank} A$ | rango | Rango y subespacios |
| $\operatorname{nullity} A$ | nulidad | Rango y subespacios |
| $C(A), R(A), N(A), N(A^{\top})$ | espacio columna, espacio fila, núcleo, núcleo izquierdo | Rango y subespacios |
| $\det A$ | determinante | Determinantes |
| $\operatorname{tr} A$ | traza | Autovalores |
| $A \sim B$ | `A` es similar a `B` | Cambio de base |

## Productos internos, normas y geometría

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\langle u, v \rangle$ | el producto interno de `u` y `v` | Productos internos |
| $u \cdot v$ | el producto punto, el producto interno estándar en $\mathbb{R}^n$ | Productos internos |
| $\lVert v \rVert$ | la norma de `v`; la norma 2 salvo subíndice | Productos internos |
| $\lVert v \rVert_1, \lVert v \rVert_2, \lVert v \rVert_\infty$ | las normas L1, L2 y L-infinito | Productos internos |
| $\lVert A \rVert_F$ | norma de Frobenius | Productos internos |
| $\lVert A \rVert_2$ | norma 2 inducida, igual a $\sigma_{\max}$ | Numérica |
| $u \perp v$ | `u` es ortogonal a `v` | Productos internos |
| $U^{\perp}$ | complemento ortogonal de `U` | Productos internos |
| $\operatorname{proj}_U v$ | la proyección ortogonal de `v` sobre `U` | Proyecciones |
| $\cos\theta$ | similaridad coseno cuando se aplica a vectores normalizados | Productos internos |

## Espectros y numérica

| Símbolo | Se lee | Introducido en |
|---|---|---|
| $\lambda$ | autovalor | Autovalores |
| $\Lambda$ | matriz diagonal de autovalores | Diagonalización |
| $\sigma_1 \ge \dots \ge \sigma_r > 0$ | valores singulares, ordenados | SVD |
| $\Sigma$ | matriz diagonal de valores singulares | SVD |
| $A = U\Sigma V^{\top}$ | la descomposición en valores singulares | SVD |
| $A_k$ | la mejor aproximación de rango `k` | Rango bajo |
| $\kappa(A)$ | número de condición; $\kappa_2(A) = \sigma_{\max}/\sigma_{\min}$ | Numérica |
| $\varepsilon$ | épsilon de máquina, $2^{-52} \approx 2.22 \times 10^{-16}$ en binary64 | Numérica |
| $\text{tol}$ | una tolerancia declarada, siempre acompañada de una norma y una justificación | Numérica |
| $\approx$ | aproximadamente igual, usado solo donde se declaró una tolerancia | Numérica |
| $\hat{x}$ | una cantidad calculada, por oposición al `x` exacto | Numérica |

## Divergencias declaradas respecto de las fuentes primarias

- **Axler** desarrolla el álgebra lineal sin determinantes y los introduce tarde. Este atlas conserva ese orden pero trata al determinante como volumen orientado, que está más cerca de Strang. Ambos orígenes se citan donde los dos tratamientos difieren.
- **Strang** escribe $A = LU$ y enfatiza la column picture; **Trefethen y Bau** escriben algoritmos en una forma más cercana a lo que implementa una librería. Donde las dos notaciones chocan, este atlas usa Trefethen y Bau para todo lo numérico y Strang para todo lo geométrico, y aclara cuál rige.
- **Trefethen y Bau** usan $m \times n$ con $m \ge n$ en todo el tratamiento de mínimos cuadrados. Este atlas sigue esa convención en el material de proyección y QR y lo declara ahí.
- Algunos textos definen el producto interno como lineal en el segundo argumento. Este atlas es lineal en el primero, lo que solo importa en el caso complejo, y la elección se repite donde aparece $\mathbb{C}$.

**Conecta con:** [[linear-algebra/must-know|Lo que hay que saber]] · [[linear-algebra/theorem-registry|Registro de teoremas]] · [[linear-algebra/start-here|Empezá por acá]]
