---
title: Productos Internos, Normas y Ortogonalidad
description: Productos internos axiomáticos, normas y métricas, Cauchy-Schwarz, ángulo y similaridad coseno, complementos ortogonales, bases ortonormales, matrices ortogonales como isometrías, y Gram-Schmidt en sus dos formas.
tags: [linear-algebra, structure, branch-index]
order: 30
updated: 2026-07-24
featured: false
draft: false
---

# Productos Internos, Normas y Ortogonalidad

## Introducción

Un espacio vectorial no tiene noción de longitud ni de ángulo hasta que se la agregás. Un producto interno es ese agregado, y una vez que existe quedan disponibles la geometría, la proyección, los mínimos cuadrados, el teorema espectral y la similaridad coseno.

## Por qué importa

La similaridad coseno en un sistema de retrieval es un producto interno sobre vectores normalizados, y nada más. Entenderla como geometría en vez de como fórmula es lo que te permite razonar sobre normalización, anisotropía y la diferencia entre distancia y ángulo.

## Modelo mental

Un producto interno asigna un número a un par de vectores, es simétrico, es lineal en cada ranura, y es positivo sobre vectores no nulos. La longitud es la raíz de un vector consigo mismo; el ángulo se define de modo que Cauchy-Schwarz haga legal al coseno.

## Preguntas que responde esta rama

- ¿Por qué exactamente estos axiomas te dan una noción usable de ángulo?
- ¿Qué afirma realmente Cauchy-Schwarz, y por qué es la desigualdad que hace definible el ángulo?
- ¿Por qué Gram-Schmidt clásico pierde ortogonalidad, y qué cambia la versión modificada?

## Alcance

Los axiomas de producto interno, el producto punto como una instancia, normas y espacios normados, las normas L1, L2, L-infinito y Frobenius, Cauchy-Schwarz, desigualdad triangular, ángulo y similaridad coseno, ortogonalidad y complementos ortogonales, bases ortonormales, matrices ortogonales como isometrías, y Gram-Schmidt clásico y modificado.

## Fuera de alcance

Espacios de Hilbert y completitud, espacios de Banach, topología métrica general, y espacios de Hilbert con núcleo reproductor. El kernel trick se nombra donde podría confundir y no se desarrolla.

## Dependencias

Espacios vectoriales y bases. Es prerrequisito de proyección, mínimos cuadrados, teorema espectral y de todo lo de la rama de embeddings. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `what-an-inner-product-adds-to-a-vector-space` — Los axiomas, motivados por lo que hace falta para que longitud y ángulo se comporten.
- `norms-and-what-each-one-measures` — L1, L2, L-infinito y Frobenius, con la forma de cada bola unitaria dibujada y el caso de uso de cada una.
- `cauchy-schwarz-and-why-angle-is-legal` — La desigualdad, su demostración, y el hecho de que es lo que permite definir el coseno.
- `the-triangle-inequality` — Demostrada desde Cauchy-Schwarz, y conectada con los axiomas de norma.
- `angle-and-cosine-similarity` — La similaridad coseno derivada como geometría, mucho antes de cualquier mención de embeddings.
- `orthogonality-and-orthogonal-complements` — El complemento como subespacio, y la descomposición que induce.
- `orthonormal-bases-and-why-they-are-easier` — Las coordenadas se vuelven productos internos, y la matriz de cambio de base se vuelve su propia transpuesta.
- `orthogonal-matrices-are-isometries` — Preservación de norma demostrada, y la consecuencia de que las transformaciones ortogonales no amplifican error.
- `classical-gram-schmidt-and-its-failure` — El algoritmo, y después una matriz donde pierde ortogonalidad visiblemente, medida en norma de Frobenius.
- `modified-gram-schmidt-and-what-it-fixes` — El reordenamiento, por qué ayuda, y la afirmación honesta de que aun así no es tan bueno como Householder.

## Hito de Spectra

Spectra v6. Producto interno abstracto, las cuatro normas, similaridad coseno, ambas variantes de Gram-Schmidt, y una medición de la pérdida de ortogonalidad de cada una.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Desigualdad de Cauchy-Schwarz | `demostrado` | Demostrada con el argumento cuadrático estándar, con el caso de igualdad caracterizado. |
| Desigualdad triangular | `demostrado` | Derivada de Cauchy-Schwarz. |
| Pitágoras para vectores ortogonales | `demostrado` | Una demostración de tres líneas que hace inmediata la geometría de la proyección. |
| Las matrices ortogonales preservan la norma 2 | `demostrado` | Demostrado desde la propiedad de adjunta de la transpuesta. |
| Todo espacio con producto interno de dimensión finita tiene una base ortonormal | `demostrado` | Demostrado constructivamente por Gram-Schmidt, que es por qué la demostración también es el algoritmo. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Cauchy-Schwarz vale para todos los pares generados, dentro de una tolerancia declarada sobre floats.
- La desigualdad triangular vale para todos los pares generados, dentro de una tolerancia declarada.
- Las matrices ortogonales preservan la norma 2 dentro de una tolerancia justificada por el épsilon de máquina.
- El valor medido de la norma de Q transpuesta Q menos la identidad se mantiene por debajo de una tolerancia declarada y dependiente del algoritmo, y las dos variantes de Gram-Schmidt declaran tolerancias distintas.

## Modos de fallo numérico

Gram-Schmidt clásico pierde ortogonalidad proporcionalmente al cuadrado del número de condición; el modificado la pierde proporcionalmente al número de condición. Ambas se miden sobre la misma entrada en Spectra v6 en vez de compararse por reputación.

## Misconceptions desarmadas

- «Similaridad coseno y distancia euclídea son métricas distintas con significados distintos.» Sobre vectores normalizados inducen el mismo ranking, y el atlas lo demuestra.
- «Normalizar es un detalle de preprocesamiento.» Cambia en qué geometría estás trabajando.
- «Gram-Schmidt es Gram-Schmidt.» Las variantes clásica y modificada producen ortogonalidad medibleme nte distinta sobre la misma entrada.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 6 — Fuente primaria del tratamiento axiomático de productos internos y ortogonalidad.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 2, 3, 7 y 8 — Fuente primaria de normas, matrices ortogonales y la comparación de estabilidad de Gram-Schmidt.
- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2.ª edición, capítulo 19 — Fuente primaria de las cotas de pérdida de ortogonalidad citadas en esta rama.

**Conecta con:** [[linear-algebra/projections-least-squares-and-qr/index|Proyecciones, Mínimos Cuadrados y QR]] · [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similaridad y Geometría Semántica]] · [[linear-algebra/spectra-roadmap|Spectra]]
