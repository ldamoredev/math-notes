---
title: Matrices Simétricas, Teorema Espectral y Formas Cuadráticas
description: Por qué la simetría fuerza autovalores reales y una base ortonormal de autovectores, formas cuadráticas como elipsoides, definitud y sus criterios, Cholesky, cociente de Rayleigh, y la covarianza como objeto geométrico.
tags: [linear-algebra, spectral, branch-index]
order: 33
updated: 2026-07-24
featured: false
draft: false
---

# Matrices Simétricas, Teorema Espectral y Formas Cuadráticas

## Introducción

Las matrices simétricas son el caso bien portado: sus autovalores son siempre reales, sus autovectores siempre se pueden elegir ortonormales, y siempre son diagonalizables. El teorema espectral es el enunciado de eso, y es el teorema más útil del área.

## Por qué importa

Matrices de covarianza, matrices de Gram, hessianos y laplacianos de grafos son simétricos. Todos ellos se descomponen en direcciones ortogonales con factores de escala reales, que es lo que hace posibles el análisis de componentes principales, la SVD y la optimización de segundo orden.

## Modelo mental

Una matriz simétrica estira el espacio a lo largo de un conjunto de ejes mutuamente perpendiculares. Encontrá esos ejes y la matriz se vuelve una lista diagonal de factores de estiramiento. La forma cuadrática que define es un elipsoide cuyos ejes principales son exactamente esas direcciones.

## Preguntas que responde esta rama

- ¿Por qué la simetría fuerza autovalores reales, cuando una matriz real general puede no tener ninguno?
- ¿Por qué los autovectores siempre se pueden elegir ortogonales, y qué significa eso geométricamente?
- ¿Cuál es la diferencia entre una matriz simétrica y una definida positiva?

## Alcance

Matrices simétricas, autovalores reales, diagonalización ortogonal, teorema espectral, formas cuadráticas, clasificación en definida positiva, semidefinida positiva e indefinida, criterios de definitud incluyendo autovalores, pivotes y menores principales, factorización de Cholesky, elipsoides y ejes principales, covarianza como objeto geométrico, y cociente de Rayleigh.

## Fuera de alcance

Operadores normales y hermíticos en generalidad completa, el teorema espectral complejo más allá de su enunciado, análisis matricial de funciones de matrices, y programación semidefinida.

## Dependencias

Autovalores y diagonalización para la maquinaria, productos internos y ortogonalidad para la parte ortogonal. Es prerrequisito directo de la SVD. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `why-symmetry-forces-real-eigenvalues` — La demostración, que es corta y vale la pena leer, y qué dice sobre la geometría.
- `the-spectral-theorem` — Enunciado, hipótesis, demostración, y la lista explícita de qué falla sin simetría.
- `orthogonal-diagonalization-in-practice` — La descomposición calculada, con la ortogonalidad de los autovectores calculados medida en vez de asumida.
- `quadratic-forms-are-ellipsoids` — La forma, la superficie que define, y los ejes que el teorema espectral te entrega.
- `positive-definite-semi-definite-indefinite` — Tres clases, sus formas geométricas, y los tests de clasificación.
- `criteria-for-definiteness` — Autovalores, pivotes y menores principales líderes, con el costo de cada test comparado.
- `cholesky-as-a-definiteness-oracle` — La factorización, y por qué su fallo es el test de definitud confiable más barato.
- `covariance-as-a-geometric-object` — Una matriz de covarianza leída como elipsoide, preparada acá y usada después por PCA.
- `the-rayleigh-quotient` — La caracterización variacional de los autovalores, y por qué importa para los métodos iterativos.

## Hito de Spectra

Spectra v10. Eigensolver simétrico, diagonalización ortogonal, clasificación de formas cuadráticas, Cholesky, y la visualización elipsoidal de una forma cuadrática.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Una matriz simétrica real tiene solo autovalores reales | `demostrado` | Demostración corta vía el producto interno complejo, incluida completa. |
| Teorema espectral para matrices simétricas reales | `demostrado` | Toda matriz simétrica real es ortogonalmente diagonalizable. Demostrado, con cada hipótesis ejercitada. |
| Autovectores de una matriz simétrica para autovalores distintos son ortogonales | `demostrado` | Una demostración de tres líneas que carga la mayor parte de la intuición del teorema. |
| Una matriz simétrica es definida positiva si y solo si todos sus autovalores son positivos | `demostrado` | Demostrado en ambas direcciones vía la descomposición espectral. |
| La factorización de Cholesky existe si y solo si la matriz es definida positiva | `demostrado` | Demostración constructiva; el algoritmo y el teorema son el mismo objeto. |
| Criterio de Sylvester | `citado` | Citado a Horn y Johnson; la demostración es más larga que su valor pedagógico en este punto y el atlas lo dice. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Una matriz simétrica produce autovalores con parte imaginaria nula dentro de una tolerancia declarada.
- La norma de A menos Q Lambda Q transpuesta se mantiene dentro de una tolerancia declarada.
- La norma de Q transpuesta Q menos la identidad se mantiene dentro de una tolerancia declarada.
- Cholesky tiene éxito exactamente sobre las entradas clasificadas como definidas positivas, y los casos de borde se reportan en vez de esconderse.

## Modos de fallo numérico

La definitud es una condición de borde y el punto flotante se lleva mal con los bordes. Una matriz definida positiva por un margen menor al error de redondeo puede fallar Cholesky, y una matriz semidefinida puede parecer indefinida por un autovalor negativo diminuto. Ambas se demuestran con ejemplos con seed.

## Misconceptions desarmadas

- «Simétrica significa definida positiva.» La simetría da autovalores reales; la definitud además exige que sean positivos.
- «Un autovalor negativo diminuto significa que la matriz es indefinida.» Sobre una matriz semidefinida suele significar redondeo, y distinguir los casos requiere una tolerancia declarada.
- «El teorema espectral es un caso especial que casi nunca aplica.» Covarianza, Gram, hessiano y laplaciano son todas simétricas.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 7 — Fuente primaria del teorema espectral en formulación de operadores.
- Roger A. Horn y Charles R. Johnson, *Matrix Analysis*, 2.ª edición, Cambridge, 2012, capítulos 4 y 7 — Fuente primaria de criterios de definitud y formas cuadráticas.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 6 — Se usa para la lectura geométrica elipsoidal y los ejemplos concretos.

**Conecta con:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]] · [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]] · [[linear-algebra/spectra-roadmap|Spectra]]
