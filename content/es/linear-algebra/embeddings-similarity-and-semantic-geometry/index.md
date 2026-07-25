---
title: Embeddings, Similaridad y Geometría Semántica
description: Un embedding como objeto puramente geométrico: coseno versus producto interno versus distancia euclídea, normalización, anisotropía, reducción de dimensionalidad, búsqueda exacta versus aproximada, y recall.
tags: [linear-algebra, applied, branch-index]
order: 36
updated: 2026-07-24
featured: false
draft: false
---

# Embeddings, Similaridad y Geometría Semántica

## Introducción

Un embedding es un punto en un espacio vectorial. Todo lo que un sistema de retrieval hace con él —puntuar, rankear, indexar, reducir— es álgebra lineal, y esta rama lo trata exactamente como eso y nada más.

## Por qué importa

Esta rama cierra el arco que originó el atlas. La observación de que los conceptos relacionados caen cerca entre sí en un espacio de embeddings es la razón por la que existe este repositorio, y el objetivo es poder reconstruir esa maquinaria desde los axiomas sin importar una sola librería.

## Modelo mental

Vectores en un espacio de dimensión alta con producto interno. La similaridad es un ángulo o un producto interno. El retrieval es encontrar los puntos más cercanos. La geometría es completamente ordinaria; lo que no es ordinario es de dónde salieron los puntos, y esa parte pertenece al AI Atlas.

## Preguntas que responde esta rama

- ¿Cuándo la similaridad coseno, el producto interno y la distancia euclídea dan el mismo ranking, y cuándo divergen?
- ¿Cuánta calidad de retrieval cuesta realmente la reducción de dimensionalidad, medida en vez de adivinada?
- ¿Qué parte de «los conceptos relacionados quedan cerca» es geometría y qué parte es entrenamiento?

## Alcance

Un embedding como objeto puramente geométrico, similaridad coseno versus producto interno versus distancia euclídea, el efecto de la normalización, anisotropía de los espacios de embeddings, reducción de dimensionalidad vía SVD y su costo en calidad de retrieval, búsqueda exacta por fuerza bruta, índices aproximados construidos con proyección aleatoria o clustering, recall en k medido contra la búsqueda exacta, y el relato honesto de qué explica y qué no explica la geometría.

## Fuera de alcance

Cómo se entrenan los modelos de embeddings, objetivos contrastivos, tokenización, arquitectura transformer, fine-tuning, y cualquier evaluación de un modelo en vez de una geometría. Todo eso pertenece al AI Atlas, que se enlaza en vez de duplicarse.

## Dependencias

Productos internos y ortogonalidad, la SVD, y geometría en dimensión alta. Es la rama de aplicación terminal del atlas. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `an-embedding-is-a-point-in-a-vector-space` — El objeto despojado de su contexto de machine learning y tratado como geometría.
- `cosine-inner-product-and-euclidean-distance` — Tres scores, las condiciones exactas bajo las cuales coinciden, y la demostración de la equivalencia sobre la esfera unitaria.
- `what-normalization-changes` — En qué geometría estás trabajando antes y después, y qué cuesta la elección.
- `anisotropy-and-why-the-space-is-not-uniform` — Sesgo direccional medido en espacios de embeddings, enunciado como propiedad observada con su fuente.
- `dimensionality-reduction-and-its-price` — SVD truncada aplicada a embeddings, con recall medido contra la línea base sin comprimir.
- `exact-search-is-a-matrix-product` — El retrieval por fuerza bruta escrito como un único producto matriz-vector, con su costo y su exactitud.
- `approximate-indexes-from-random-projection` — Un índice construido con la maquinaria de proyección de la rama anterior, y el recall que sacrifica.
- `recall-at-k-and-the-speed-quality-trade-off` — El protocolo de medición, y por qué un speedup reportado sin número de recall no es un resultado.
- `what-geometry-explains-and-what-it-does-not` — El límite honesto: la geometría es el lenguaje donde la estructura entrenada puede expresarse y medirse, no lo que puso la estructura ahí.

## Hito de Spectra

Spectra v14. Un motor de retrieval sin ninguna dependencia de álgebra lineal: almacenamiento, normalización, scoring, búsqueda exacta, reducción por SVD, índice aproximado y harness de recall. Embeddings sintéticos con estructura conocida, o fixtures precomputados con origen y licencia declarados.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Sobre vectores unitarios, similaridad coseno y distancia euclídea inducen el mismo ranking | `demostrado` | Una demostración de dos líneas, y la razón por la que normalizar es una decisión de modelado y no un paso de formato. |
| La mejor aproximación de rango k de una matriz de embeddings es su SVD truncada | `demostrado` | Eckart-Young aplicado acá; la consecuencia sobre la calidad del retrieval se mide, no se deriva. |
| La proyección aleatoria preserva distancias de a pares dentro de una distorsión declarada | `citado` | Johnson-Lindenstrauss traído de la rama anterior con la misma diferencia. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- El recall en k siempre se mide contra la búsqueda exacta por fuerza bruta sobre los mismos datos y la misma seed.
- Los vectores normalizados tienen norma unitaria dentro de una tolerancia declarada, y la tolerancia se explicita.
- El ranking por coseno y el euclídeo coinciden sobre vectores normalizados, verificado como property test.
- Todo speedup reportado viene acompañado del recall que costó.

## Modos de fallo numérico

La similaridad coseno entre vectores casi idénticos es una diferencia de cantidades casi iguales y pierde precisión exactamente donde el ranking es más ajustado. Normalizar un vector cuya norma está cerca del umbral de underflow produce basura. Ambos casos reciben manejo explícito y test explícito.

## Misconceptions desarmadas

- «La geometría descubre significado.» El entrenamiento puso la estructura ahí; el álgebra lineal es el lenguaje donde puede expresarse y medirse.
- «La aritmética vectorial de conceptos funciona de forma confiable.» Funciona a veces, bajo condiciones, y el atlas declara las condiciones en vez de repetir el ejemplo famoso.
- «La similaridad coseno es una métrica distinta de la distancia euclídea.» Sobre vectores normalizados rankean idéntico, y la demostración son tres líneas.
- «Reducir dimensiones es gratis si el error es chico.» Un error de reconstrucción chico igual puede reordenar los primeros resultados, y solo una medición de recall lo resuelve.

## Fuentes primarias

- Stephen Boyd y Lieven Vandenberghe, *Introduction to Applied Linear Algebra*, Cambridge, 2018 — Fuente primaria del álgebra lineal aplicada de similaridad y mínimos cuadrados.
- Avrim Blum, John Hopcroft y Ravindran Kannan, *Foundations of Data Science*, capítulo 2 — Fuente primaria del comportamiento en dimensión alta que subyace al retrieval.
- Literatura de approximate nearest neighbour, citada por afirmación — Se usa solo como contexto de aplicación. Ninguna afirmación sobre la geometría se apoya en ella.
- AI Atlas, https://ldamoredev.github.io/ai-notes — Donde vive el lado de modelos de los embeddings. Enlazado, nunca duplicado.

**Conecta con:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|Geometría en Dimensión Alta y el Fracaso de la Intuición]] · [[linear-algebra/inner-products-norms-and-orthogonality/index|Productos Internos, Normas y Ortogonalidad]] · [[linear-algebra/spectra-roadmap|Spectra]]
