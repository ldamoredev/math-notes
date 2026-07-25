---
title: Descomposición en Valores Singulares y Estructura de Rango Bajo
description: Toda transformación lineal es una rotación, un escalado y una rotación. Valores singulares, rango numérico, pseudoinversa, Eckart-Young, SVD truncada, PCA, compresión y el vínculo con los cuatro subespacios.
tags: [linear-algebra, spectral, branch-index]
order: 34
updated: 2026-07-24
featured: false
draft: false
---

# Descomposición en Valores Singulares y Estructura de Rango Bajo

## Introducción

Toda transformación lineal, de cualquier forma, es una rotación seguida de un escalado alineado con los ejes seguido de otra rotación. Eso es la descomposición en valores singulares, y es el resultado técnico más importante de este atlas.

## Por qué importa

La SVD da rango numérico, pseudoinversa, número de condición, la mejor aproximación de rango bajo, análisis de componentes principales y los cuatro subespacios, todo desde una sola factorización. Cuando una caja negra de un sistema en producción hace algo con matrices, generalmente hace esto.

## Modelo mental

Tomá la esfera unitaria. Cualquier transformación lineal la manda a un elipsoide. Las direcciones de los ejes del elipsoide y sus longitudes son exactamente lo que reporta la SVD, y las direcciones de entrada que van a esos ejes son la otra mitad.

## Preguntas que responde esta rama

- ¿Por qué toda matriz, incluidas las no cuadradas y las singulares, tiene una SVD?
- ¿Qué promete exactamente el teorema de Eckart-Young sobre el truncamiento, y en qué normas?
- ¿Cómo se leen los cuatro subespacios fundamentales desde U y V?

## Alcance

El enunciado y la geometría de la SVD, la relación con los autovalores de A transpuesta A y A A transpuesta, valores singulares y rango numérico, pseudoinversa y mínimos cuadrados de norma mínima, los cuatro subespacios leídos desde U y V, SVD truncada, teorema de Eckart-Young, análisis de componentes principales, compresión, y el número de condición como cociente de valores singulares extremos.

## Fuera de alcance

Algoritmos de SVD aleatorizada más allá de una mención, descomposiciones tensoriales, e internals de la bidiagonalización de Golub-Kahan, que se nombra como el algoritmo real y no se implementa en esta etapa.

## Dependencias

El teorema espectral para el argumento de existencia, la ortogonalidad para la geometría, y rango y los cuatro subespacios para la lectura estructural. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `every-matrix-is-a-rotation-a-scaling-and-a-rotation` — El enunciado geométrico primero, con el dibujo de esfera a elipsoide construido antes de cualquier fórmula.
- `the-svd-exists-for-every-matrix` — La demostración de existencia vía el teorema espectral aplicado a A transpuesta A.
- `singular-values-are-not-eigenvalues` — La relación, los casos donde coinciden, y los casos donde confundirlos es un bug.
- `numerical-rank-from-singular-values` — El cálculo honesto de rango, con el umbral como argumento obligatorio y justificado.
- `the-pseudoinverse` — Construida desde la SVD, y mostrada como la que da la solución de mínimos cuadrados de norma mínima.
- `the-four-subspaces-from-u-and-v` — El cuadro estructural completo, obtenido gratis una vez que existe la factorización.
- `eckart-young-and-optimal-truncation` — El teorema, el bosquejo de su demostración, y el enunciado exacto de qué norma optimiza.
- `truncated-svd-and-the-error-you-can-predict` — El error es igual al siguiente valor singular, así que el costo del truncamiento se conoce antes de truncar.
- `pca-through-the-svd` — PCA derivado como datos centrados más una SVD truncada, con el paso de centrado destacado aparte.
- `condition-number-from-singular-values` — La definición, y por qué este es el número que predice la amplificación del error.

## Hito de Spectra

Spectra v11 y v12. La SVD implementada desde cero, y después truncamiento, verificación de Eckart-Young, PCA y un estudio de compresión con error medido contra k.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Toda matriz real tiene una descomposición en valores singulares | `demostrado` | Demostrado vía el teorema espectral aplicado a A transpuesta A, con el caso deficiente de rango tratado explícitamente. |
| Los valores singulares son las raíces de los autovalores de A transpuesta A | `demostrado` | Demostrado directamente, e inmediatamente señalado como mala forma de calcularlos. |
| Teorema de Eckart-Young-Mirsky | `demostrado` | Demostrado para la norma espectral; el caso de Frobenius se enuncia y se cita. |
| La pseudoinversa da la solución de mínimos cuadrados de norma mínima | `demostrado` | Demostrado desde la SVD, lo que vuelve transparente el argumento. |
| El número de condición en norma 2 es el cociente entre el mayor y el menor valor singular | `demostrado` | Demostrado desde la definición de la norma 2 inducida. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- La norma de A menos U Sigma V transpuesta se mantiene dentro de una tolerancia declarada.
- U y V son ortogonales dentro de una tolerancia declarada.
- Los valores singulares son no negativos y se devuelven en orden no creciente.
- El rango numérico es la cantidad de valores singulares por encima del umbral declarado, y el umbral es parte del resultado devuelto.
- El número de condición en norma 2 es sigma max sobre sigma min dentro de una tolerancia declarada.

## Modos de fallo numérico

Formar A transpuesta A explícitamente eleva al cuadrado el número de condición y destruye los valores singulares chicos: para una matriz con número de condición de diez a la octava, los valores singulares más chicos calculados así no tienen ningún dígito correcto. El atlas implementa la ruta ingenua, mide el daño, y después nombra el enfoque de bidiagonalización que usan las librerías de producción.

## Misconceptions desarmadas

- «La SVD es solo la descomposición espectral para matrices no cuadradas.» Aplica a toda matriz incluidas las cuadradas diagonalizables, donde en general difiere de la descomposición espectral.
- «Truncar a rango k pierde una cantidad impredecible.» Eckart-Young dice que el error en norma espectral es exactamente el siguiente valor singular.
- «PCA y SVD son técnicas distintas.» PCA es una SVD truncada de datos centrados, y el centrado es la única diferencia que importa.

## Fuentes primarias

- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 4 a 5 y 31 — Fuente primaria de la SVD como idea organizadora del álgebra lineal numérica.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, capítulos 2 y 8 — Fuente primaria de los algoritmos y del enfoque de bidiagonalización.
- Carl Eckart y Gale Young, «The approximation of one matrix by another of lower rank», Psychometrika, 1936 — El resultado original de aproximación de rango bajo, citado a la fuente y no a una reseña.
- Stephen Boyd y Lieven Vandenberghe, *Introduction to Applied Linear Algebra*, Cambridge, 2018 — Se usa para la lectura aplicada de la estructura de rango bajo.

**Conecta con:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|Geometría en Dimensión Alta y el Fracaso de la Intuición]] · [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similaridad y Geometría Semántica]] · [[linear-algebra/spectra-roadmap|Spectra]]
