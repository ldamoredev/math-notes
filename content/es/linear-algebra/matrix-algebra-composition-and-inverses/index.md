---
title: Álgebra de Matrices, Composición e Inversas
description: El producto de matrices derivado de la composición de funciones en vez de afirmado como regla, la no conmutatividad leída geométricamente, transpuesta, bloques, invertibilidad y el costo real de un producto.
tags: [linear-algebra, maps, branch-index]
order: 26
updated: 2026-07-24
featured: false
draft: false
---

# Álgebra de Matrices, Composición e Inversas

## Introducción

El producto de matrices no es una regla para memorizar. Es lo que obtenés cuando preguntás qué matriz representa la composición de dos transformaciones lineales, y la extraña fórmula fila por columna cae de esa pregunta.

## Por qué importa

Todo stack de deep learning, todo pipeline gráfico y todo solver es una cadena de transformaciones lineales compuestas. Quien sabe por qué el producto se ve así puede razonar sobre asociatividad, costo y orden; quien lo memorizó solo puede reproducirlo.

## Modelo mental

Aplicá una transformación, después otra. La matriz del resultado es el producto. La no conmutatividad se vuelve obvia: rotar y después shear no es shear y después rotar, y podés dibujar la diferencia.

## Preguntas que responde esta rama

- ¿Por qué la fórmula del producto tiene esa forma, y qué se rompería si tuviera otra?
- ¿Qué significa geométricamente que AB y BA sean en general distintas?
- ¿Cuándo existe una inversa, y por qué calcularla es casi siempre la movida equivocada?

## Alcance

Producto de matrices derivado de la composición, no conmutatividad leída geométricamente, asociatividad y su demostración, la identidad, inversas y condiciones de existencia, transpuesta y su significado, matrices por bloques, y el costo de un producto junto con conciencia de Strassen.

## Fuera de alcance

Multiplicación rápida de matrices como área de investigación, blocking cache-aware y kernels SIMD, y detalles de implementación de BLAS. La ingeniería de performance del kernel pertenece a Low-Level Atlas I y al WebAssembly AI Atlas.

## Dependencias

Transformaciones lineales y sus matrices. Es requisito para eliminación, factorización y todo algoritmo posterior. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `deriving-matrix-multiplication-from-composition` — La fórmula derivada paso a paso desde lo que la composición debe hacerle a un vector base.
- `why-ab-is-not-ba` — La no conmutatividad como hecho geométrico, con dos operaciones que podés ver y una que podés calcular.
- `associativity-and-why-it-saves-work` — La demostración, más la consecuencia práctica de que el orden de asociación cambia la cuenta de operaciones.
- `identity-inverse-and-invertibility-conditions` — Varias caracterizaciones equivalentes de invertibilidad, reunidas y demostradas.
- `the-transpose-and-what-it-means` — La transpuesta introducida por su propiedad definitoria respecto del producto interno, no como un giro de índices.
- `block-matrices-as-structured-composition` — Bloques como transformaciones entre subespacios, y por qué la aritmética sigue funcionando.
- `the-cost-of-a-matrix-product` — La cuenta cúbica, medida en vez de citada, con Strassen mencionado y no implementado.
- `never-compute-an-inverse` — Por qué resolver le gana a invertir, en exactitud y en costo, con la comparación de residuos que lo demuestra.

## Hito de Spectra

Spectra v2. Composición de transformaciones, el producto derivado, la misma transformación en bases distintas, y la relación de similaridad implementada y testeada.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| La matriz de una composición es el producto de las matrices | `demostrado` | Derivado en vez de afirmado; esa derivación es el punto de la rama. |
| El producto de matrices es asociativo | `demostrado` | Demostrado vía composición de funciones, lo que lo convierte en un argumento de una línea en vez de un cálculo de índices. |
| Una matriz cuadrada tiene inversa bilateral si y solo si es invertible como transformación | `demostrado` | Conecta el enunciado matricial con el resultado sobre biyecciones. |
| La transpuesta satisface la propiedad de adjunta respecto del producto interno | `demostrado` | Enunciado y demostrado para el caso real; se señala el caso complejo conjugado. |
| (AB) transpuesta es igual a B transpuesta por A transpuesta | `demostrado` | Demostrado desde la propiedad de adjunta y no por manipulación de índices. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- matrix(T compuesta con S) es igual a matrix(T) por matrix(S), exactamente sobre racionales.
- El producto de matrices es asociativo dentro de una tolerancia declarada sobre floats, y la deriva se reporta.
- A por su inversa da la identidad dentro de una tolerancia justificada por el número de condición, nunca por igualdad exacta.
- La misma transformación en dos bases da matrices similares.

## Modos de fallo numérico

El producto de matrices en punto flotante no es asociativo, y la discrepancia crece con el número de condición y con la dimensión. Invertir una matriz y multiplicar es medibleme nte peor que resolver, y Spectra mide ambas cosas.

## Misconceptions desarmadas

- «El producto de matrices es fila por columna porque esa es la definición.» Es así porque la composición lo fuerza.
- «A inversa por b es cómo se resuelve Ax = b.» Es cómo se obtiene una respuesta peor más lentamente.
- «La transpuesta simplemente da vuelta la matriz.» Da vuelta los índices, pero significa la adjunta, y ese significado es lo que sobrevive a un cambio de base.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 3 — Fuente primaria de la derivación composición-primero.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, Johns Hopkins, 2013, capítulo 1 — Fuente primaria de la estructura computacional y el costo de los productos de matrices.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 1 a 3 — Fuente primaria de la lectura por espacio columna del producto.

**Conecta con:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]] · [[linear-algebra/linear-maps-and-their-matrices/index|Transformaciones Lineales y sus Matrices]] · [[linear-algebra/spectra-roadmap|Spectra]]
