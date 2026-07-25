---
title: Sistemas Lineales, Eliminación y Factorización
description: Lecturas por filas y por columnas de un sistema, eliminación gaussiana, formas escalonadas, pivotes, pivoteo parcial y por qué no es opcional, LU y PLU, y por qué nadie invierte una matriz para resolver un sistema.
tags: [linear-algebra, maps, branch-index]
order: 27
updated: 2026-07-24
featured: false
draft: false
---

# Sistemas Lineales, Eliminación y Factorización

## Introducción

Resolver Ax = b es la pregunta más vieja del área y todavía la que más software resuelve sutilmente mal. La eliminación es el algoritmo, LU es lo que la eliminación realmente produce, y el pivoteo es lo que evita que se desarme.

## Por qué importa

Toda regresión, todo paso de física y todo loop interno de optimizador resuelve un sistema lineal. La diferencia entre un solver que reporta una respuesta plausible y equivocada y uno que reporta residuo y estimación de condicionamiento es la diferencia entre una demo y producción.

## Modelo mental

La eliminación es una secuencia de transformaciones lineales aplicadas a A hasta volverla triangular. Registrar esas transformaciones da L; el resultado triangular es U; permutar filas por estabilidad da P.

## Preguntas que responde esta rama

- ¿Qué le hace la eliminación a la geometría del sistema, y por qué el conjunto solución sobrevive?
- ¿Por qué el pivoteo parcial es necesario incluso cuando ningún pivote es exactamente cero?
- Cuando un sistema no tiene solución o tiene infinitas, ¿qué debería devolver el solver?

## Alcance

Sistemas como ecuación matricial, la row picture y la column picture, eliminación gaussiana, forma escalonada y escalonada reducida, pivotes, pivoteo parcial y su necesidad, factorización LU y PLU, sustitución hacia adelante y hacia atrás, sistemas inconsistentes e indeterminados, costo computacional, y por qué nunca se forma una inversa para resolver un sistema.

## Fuera de alcance

Solvers directos sparse y ordenamientos que reducen fill-in más allá de la introducción en Spectra v15, factorización paralela y distribuida, e internals de las rutinas LAPACK de producción.

## Dependencias

Álgebra de matrices, composición e inversas. Alimenta rango, los cuatro subespacios, el determinante y mínimos cuadrados. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `the-row-picture-and-the-column-picture` — Dos lecturas del mismo sistema, y las preguntas que cada una responde naturalmente.
- `elimination-as-a-sequence-of-linear-maps` — Las operaciones de fila reconocidas como transformaciones lineales invertibles, que es por qué se preserva el conjunto solución.
- `echelon-and-reduced-echelon-form` — Las dos formas canónicas, su estado de unicidad, y para qué sirve cada una.
- `pivots-free-variables-and-solution-structure` — Leer el conjunto solución completo desde la forma escalonada, incluido el caso inconsistente.
- `why-partial-pivoting-is-not-optional` — Un pivote chico destruye la exactitud sin ser nunca cero, demostrado con un ejemplo de dos por dos.
- `lu-and-plu-factorization` — Qué produce realmente la eliminación, y por qué guardarlo le gana a rehacerlo.
- `forward-and-backward-substitution` — Las dos resoluciones triangulares, su costo y su estabilidad regresiva.
- `no-solution-and-infinitely-many-solutions` — Qué debería devolver un solver en cada caso, y por qué devolver un vector igual es un bug.
- `solve-do-not-invert` — La comparación de exactitud y costo, medida sobre una familia de matrices con condicionamiento controlado.

## Hito de Spectra

Spectra v3. Eliminación gaussiana, pivoteo parcial, LU y PLU, resoluciones triangulares, detección de singularidad y costo medido, más un harness que compara corridas con y sin pivoteo.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Las operaciones de fila preservan el conjunto solución | `demostrado` | Demostrado exhibiendo la inversa de cada operación elemental. |
| Toda matriz tiene una factorización PLU con pivoteo parcial | `demostrado` | Demostración constructiva, que es simultáneamente el algoritmo. |
| La forma escalonada reducida es única | `demostrado` | Se demuestra porque la unicidad es lo que permite leer el rango desde la forma. |
| Las resoluciones triangulares son regresivamente estables | `citado` | Citado a Higham; el análisis completo excede el nivel donde aparece primero y el atlas lo dice. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- PA es igual a LU dentro de una tolerancia declarada, con la norma explicitada.
- El residuo de una solución calculada se reporta y nunca se asume cero.
- Los multiplicadores producidos por el pivoteo parcial están acotados por uno en valor absoluto.
- Un sistema inconsistente se reporta como inconsistente en vez de devolverse como respuesta de mínimos cuadrados sin decirlo.

## Modos de fallo numérico

Los pivotes chicos amplifican el error catastróficamente. La matriz de Hilbert produce una solución calculada completamente equivocada mientras su residuo parece chico, que es la demostración canónica de que un residuo chico no es evidencia de una respuesta correcta.

## Misconceptions desarmadas

- «Un residuo chico significa una solución exacta.» Significa estabilidad regresiva, y el error hacia adelante también depende del condicionamiento.
- «El pivoteo solo hace falta cuando un pivote es cero.» Un pivote apenas chico alcanza para perder la mayoría de los dígitos disponibles.
- «La eliminación es exacta porque las operaciones son simples.» Cada operación redondea, y los redondeos se acumulan.

## Fuentes primarias

- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 20 a 22 — Fuente primaria de eliminación, pivoteo y estabilidad.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, capítulo 3 — Fuente primaria de LU, PLU y su organización computacional.
- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2.ª edición, SIAM, 2002, capítulo 9 — Fuente primaria del análisis de error de eliminación y sustitución.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 2 — Se usa para las row y column pictures y los ejemplos concretos trabajados.

**Conecta con:** [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]] · [[linear-algebra/spectra-roadmap|Spectra]]
