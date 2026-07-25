---
title: Determinantes, Volumen y Orientación
description: El determinante como factor de escala de volumen orientado de una transformación lineal, caracterizado axiomáticamente, calculado vía LU, con la expansión de cofactores como consecuencia y nunca como definición.
tags: [linear-algebra, structure, branch-index]
order: 29
updated: 2026-07-24
featured: false
draft: false
---

# Determinantes, Volumen y Orientación

## Introducción

El determinante es el factor por el cual una transformación lineal escala el volumen orientado. Todo lo demás sobre él, incluida la fórmula de cofactores, es consecuencia de ese único hecho geométrico.

## Por qué importa

Introducido como receta de cofactores, el determinante es un ejercicio de memoria sin significado. Introducido como volumen orientado, la multiplicatividad se vuelve obvia, el signo se vuelve orientación, y el caso nulo se vuelve colapso de una dimensión.

## Modelo mental

Pasá el cubo unitario por la transformación. Medí el volumen de lo que sale y registrá si la orientación se dio vuelta. Ese número es el determinante.

## Preguntas que responde esta rama

- ¿Por qué det(AB) es igual a det(A) por det(B), y por qué eso es obvio geométricamente y tedioso algebraicamente?
- ¿Qué significa un determinante negativo, y qué significa un determinante cero?
- ¿Por qué el determinante es un mal indicador numérico de casi-singularidad?

## Alcance

Volumen orientado como definición, la caracterización axiomática como única función multilineal alternada normalizada, el efecto de cada operación elemental de fila, multiplicatividad, relación con la invertibilidad, cálculo vía LU, expansión de cofactores derivada como consecuencia, y por qué el determinante no es una medida de condicionamiento.

## Fuera de alcance

Álgebra exterior y formas diferenciales, determinantes sobre anillos conmutativos, y la teoría combinatoria de los permanentes.

## Dependencias

Sistemas lineales, eliminación y factorización, ya que el determinante se calcula desde LU. Da soporte a autovalores, aunque el atlas es explícito en que el polinomio característico no es la ruta numérica. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `the-determinant-is-a-volume` — La definición vía volumen orientado, con los dibujos de dos y tres dimensiones construidos explícitamente.
- `orientation-and-the-sign` — Qué registra el signo, por qué las reflexiones lo dan vuelta, y por qué la orientación no es una convención arbitraria.
- `the-three-defining-properties` — Alternada, multilineal y normalizada: los axiomas, y la demostración de que determinan el determinante de forma única.
- `what-row-operations-do-to-volume` — Cada operación elemental y su efecto, que es simultáneamente la regla de cálculo.
- `multiplicativity-is-obvious-geometrically` — Componer dos transformaciones multiplica dos factores de escala; la demostración algebraica sigue al dibujo.
- `determinant-through-lu` — El algoritmo práctico, su costo y su comportamiento de overflow y underflow.
- `cofactor-expansion-as-a-consequence` — Derivada, no asumida, e inmediatamente mostrada como computacionalmente inútil salvo para matrices diminutas.
- `why-determinant-does-not-measure-conditioning` — Escalar una matriz bien condicionada cambia enormemente su determinante y no cambia nada su número de condición.

## Hito de Spectra

Spectra v5. El determinante calculado vía LU, los invariantes de multiplicatividad y transpuesta testeados, y un benchmark explícito que muestra el costo factorial de la expansión de cofactores.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Hay exactamente una función multilineal alternada normalizada sobre las columnas | `demostrado` | La demostración de unicidad es lo que convierte la definición geométrica en un objeto computable. |
| det(AB) es igual a det(A) por det(B) | `demostrado` | Demostrado desde la caracterización axiomática, lo que acorta el argumento. |
| det(A transpuesta) es igual a det(A) | `demostrado` | Demostrado vía la factorización LU, lo que además explica por qué no es obvio desde el dibujo de volumen. |
| A es invertible si y solo si su determinante es no nulo | `demostrado` | Demostrado en ambas direcciones e inmediatamente matizado: no nulo no es lo mismo que numéricamente seguro. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- det(AB) es igual a det(A) por det(B) dentro de una tolerancia declarada.
- det(A transpuesta) es igual a det(A) dentro de una tolerancia declarada.
- Intercambiar dos filas cambia el signo exactamente.
- det(A) es cero exactamente cuando A es singular en aritmética exacta, y el atlas nunca usa un determinante calculado como test de singularidad.

## Modos de fallo numérico

Los determinantes hacen overflow y underflow mucho antes de que la matriz sea numéricamente interesante: para una matriz bien condicionada de tamaño cien con entradas cercanas a diez, el determinante se sale del rango de double. Escalar A por un décimo divide el determinante por diez a la n y deja el número de condición igual.

## Misconceptions desarmadas

- «El determinante mide qué tan invertible es una matriz.» No lo hace. Lo hace el número de condición.
- «La expansión de cofactores es cómo se calculan los determinantes.» Es cómo se los define en muchos cursos y cómo casi nunca se los calcula.
- «Un determinante diminuto significa una matriz casi singular.» No, sin conocer la escala de las entradas.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo de determinantes — Fuente primaria del tratamiento deliberadamente tardío y estructural de los determinantes.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 5 — Fuente primaria de la interpretación de volumen y del desarrollo por propiedades.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, capítulo 3 — Fuente primaria del cálculo de determinantes por factorización y de la discusión de overflow.

**Conecta con:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]] · [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]] · [[linear-algebra/spectra-roadmap|Spectra]]
