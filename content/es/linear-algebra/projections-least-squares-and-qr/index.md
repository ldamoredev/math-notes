---
title: Proyecciones, Mínimos Cuadrados y QR
description: La proyección ortogonal y su matriz idempotente y simétrica, las ecuaciones normales, QR por Gram-Schmidt y por Householder, mínimos cuadrados como geometría, y por qué QR le gana a las ecuaciones normales.
tags: [linear-algebra, structure, branch-index]
order: 31
updated: 2026-07-24
featured: false
draft: false
---

# Proyecciones, Mínimos Cuadrados y QR

## Introducción

Cuando un sistema no tiene solución, la respuesta honesta es encontrar el punto del conjunto alcanzable más cercano al objetivo. Ese punto es una proyección ortogonal, y los mínimos cuadrados son esa proyección escrita como algoritmo.

## Por qué importa

La regresión lineal no es un conjuro estadístico: es la proyección ortogonal de un vector de datos sobre un espacio columna. Verla geométricamente explica por qué el residuo es ortogonal al ajuste, por qué agregar una columna nunca puede aumentar el residuo, y por qué las ecuaciones normales son una mala idea numérica.

## Modelo mental

Bajá una perpendicular desde el objetivo hasta el subespacio. El pie de la perpendicular es la mejor aproximación, y lo que sobra es ortogonal a todo lo que podrías haber alcanzado.

## Preguntas que responde esta rama

- ¿Por qué el punto más cercano es aquel cuyo residuo es ortogonal al subespacio?
- ¿Por qué las ecuaciones normales elevan al cuadrado el número de condición, y cuánto cuesta eso en dígitos?
- ¿Qué te da QR que la eliminación no?

## Alcance

Proyección ortogonal sobre un subespacio, la matriz de proyección con su idempotencia y simetría, las ecuaciones normales, factorización QR por Gram-Schmidt y por reflexiones de Householder, mínimos cuadrados vía QR, residuos, regresión lineal como geometría y no como estadística, y la comparación de exactitud entre ambas rutas.

## Fuera de alcance

Inferencia estadística, intervalos de confianza, tests de hipótesis, teoría de regularización y descomposición sesgo-varianza. Eso pertenece a Mathematics Atlas III y se nombra como tal donde alguien podría esperarlo acá.

## Dependencias

Productos internos, normas y ortogonalidad. Da soporte a la SVD, la pseudoinversa y el trabajo con embeddings. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `the-closest-point-is-an-orthogonal-projection` — La caracterización demostrada, y el dibujo que la vuelve inevitable.
- `projection-matrices-are-idempotent-and-symmetric` — Ambas propiedades demostradas, y cada una interpretada geométricamente.
- `the-normal-equations` — Derivadas desde la ortogonalidad del residuo, e inmediatamente señaladas como la ruta numéricamente inferior.
- `qr-by-gram-schmidt` — La factorización leída desde la ortogonalización, con su advertencia de estabilidad arrastrada.
- `qr-by-householder-reflections` — Reflexiones en vez de proyecciones, por qué son estables, y la cuenta de operaciones.
- `least-squares-through-qr` — El algoritmo, el residuo que reporta, y qué hace cuando las columnas son dependientes.
- `linear-regression-is-geometry` — El vocabulario estadístico mapeado sobre los objetos geométricos, con la estadística misma diferida.
- `residuals-and-what-they-prove` — Un residuo chico demuestra estabilidad regresiva y no exactitud, reformulado en el contexto de mínimos cuadrados.
- `normal-equations-versus-qr-measured` — El mismo problema mal condicionado resuelto por ambas vías, con la pérdida de dígitos contada.

## Hito de Spectra

Spectra v7. Proyección ortogonal, matrices de proyección, ecuaciones normales, QR por ambas rutas, mínimos cuadrados, y un estudio de condicionamiento que cuantifica la diferencia.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| La proyección ortogonal sobre un subespacio existe y es única | `demostrado` | Existencia por construcción desde una base ortonormal, unicidad por la caracterización de ortogonalidad. |
| La matriz de proyección satisface P al cuadrado igual a P y P igual a P transpuesta | `demostrado` | Ambas demostradas directamente desde la construcción. |
| La solución de mínimos cuadrados satisface las ecuaciones normales | `demostrado` | Derivada de la ortogonalidad del residuo al espacio columna. |
| Toda matriz tiene una factorización QR | `demostrado` | Demostración constructiva vía reflexiones de Householder. |
| Householder QR es regresivamente estable | `citado` | Citado a Higham y Trefethen; el análisis completo se difiere y la diferencia se declara. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- P al cuadrado es igual a P dentro de una tolerancia declarada.
- P es igual a P transpuesta dentro de una tolerancia declarada.
- El residuo es ortogonal al espacio columna dentro de una tolerancia declarada.
- Sobre una entrada mal condicionada, la ruta QR produce menor error hacia adelante que las ecuaciones normales, y el experimento reporta ambos.

## Modos de fallo numérico

Formar A transpuesta A eleva al cuadrado el número de condición, lo que reduce a la mitad la cantidad de dígitos correctos. Sobre una matriz con número de condición de diez a la octava, las ecuaciones normales devuelven una solución sin ningún dígito correcto mientras QR todavía devuelve alrededor de ocho.

## Misconceptions desarmadas

- «Proyección y normalización son la misma clase de operación.» La proyección cambia en qué subespacio estás; la normalización cambia solo la longitud.
- «Las ecuaciones normales son la definición de mínimos cuadrados.» Son una caracterización, y la peor para computar.
- «Los mínimos cuadrados necesitan estadística para tener sentido.» Necesitan un producto interno. La estadística es una capa aparte y posterior.

## Fuentes primarias

- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 7 a 11 y 18 a 19 — Fuente primaria de QR, mínimos cuadrados y la comparación de condicionamiento.
- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 6 — Fuente primaria del tratamiento estructural de la proyección ortogonal.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, capítulo 5 — Fuente primaria de Householder QR y su organización computacional.

**Conecta con:** [[linear-algebra/inner-products-norms-and-orthogonality/index|Productos Internos, Normas y Ortogonalidad]] · [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]] · [[linear-algebra/spectra-roadmap|Spectra]]
