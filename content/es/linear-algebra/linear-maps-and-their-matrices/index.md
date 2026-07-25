---
title: Transformaciones Lineales y sus Matrices
description: La linealidad como restricción severa y útil, determinación por la acción sobre una base, núcleo e imagen, isomorfismos, y el catálogo geométrico: rotación, reflexión, escalado, shear, proyección.
tags: [linear-algebra, maps, branch-index]
order: 25
updated: 2026-07-24
featured: false
draft: false
---

# Transformaciones Lineales y sus Matrices

## Introducción

Una transformación lineal es una función que respeta la suma y el escalado. Esa única restricción es lo bastante severa como para que la función quede completamente determinada por lo que le hace a una base, y de ahí salen las matrices.

## Por qué importa

Acá aterriza la corrección central del atlas. Una matriz no es una tabla de números: es el registro de a dónde manda una transformación lineal a los vectores de una base elegida. Cada columna es una imagen. Sin base declarada, la tabla no significa nada.

## Modelo mental

Decí qué le hace la transformación a cada vector base. Escribí esas imágenes como columnas. Eso es la matriz. Todo lo demás, incluida la regla de multiplicación, se deduce.

## Preguntas que responde esta rama

- ¿Por qué la linealidad, que parece una condición leve, fija toda la función a partir de finitos valores?
- ¿De dónde sale la matriz, y por qué las columnas son imágenes de vectores base?
- ¿Qué operaciones geométricas conocidas son lineales, y cuáles lo parecen y no lo son?

## Alcance

La definición de transformación lineal, determinación por la acción sobre una base, construcción de la matriz, núcleo e imagen como subespacios, inyectividad vía el núcleo, isomorfismos, el catálogo geométrico de rotación, reflexión, escalado, shear y proyección, y transformaciones no lineales como la traslación a modo de contraste deliberado.

## Fuera de alcance

Transformaciones afines y coordenadas homogéneas más allá de la frase necesaria para explicar por qué la traslación no es lineal, álgebra multilineal y tensores, y teoría de operadores general.

## Dependencias

Coordenadas, cambio de base y similaridad. Alimenta al álgebra de matrices, a la eliminación y a todo resultado estructural posterior. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `what-linearity-actually-forbids` — La definición leída como restricción, con la sorprendente cantidad de libertad que elimina hecha explícita.
- `a-map-is-determined-by-a-basis` — El teorema que hace posibles las matrices finitas, demostrado y después implementado.
- `why-a-matrix-is-not-a-table-of-numbers` — La nota de misconception central del atlas: las columnas son imágenes y la base es parte del objeto.
- `kernel-and-image-as-subspaces` — Ambos demostrados como subespacios, y el núcleo mostrado como detector de inyectividad.
- `isomorphisms-and-what-they-preserve` — Cuándo dos espacios son el mismo para todo propósito que el álgebra lineal pueda ver.
- `rotation-reflection-scaling-shear` — El catálogo geométrico, cada uno derivado de su acción sobre una base en vez de citado.
- `projection-as-a-linear-map` — La proyección introducida estructuralmente acá, antes de que el producto interno le dé su forma ortogonal.
- `translation-is-not-linear` — El no-ejemplo instructivo, y por qué las librerías de gráficos agregan una coordenada para esquivarlo.
- `linearity-as-a-property-test` — Linealidad verificada con property-based testing en vez de por inspección, con los generadores declarados.

## Hito de Spectra

Spectra v2. Transformaciones lineales como funciones de primera clase, linealidad verificada por property testing, y la matriz derivada de la acción sobre una base declarada.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Una transformación lineal queda determinada por sus valores sobre una base | `demostrado` | Existencia y unicidad demostradas; es lo que hace posible una representación matricial. |
| El núcleo y la imagen son subespacios | `demostrado` | Dos aplicaciones del test de subespacio. |
| Una transformación lineal es inyectiva si y solo si su núcleo es trivial | `demostrado` | Demostrado en ambas direcciones y usado constantemente después. |
| Entre espacios de la misma dimensión finita, inyectiva equivale a sobreyectiva | `demostrado` | Un resultado de dimensión finita sin análogo infinito-dimensional, y el atlas lo dice. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- T(ax + by) es igual a aT(x) + bT(y) para escalares y vectores generados aleatoriamente, exactamente sobre racionales y dentro de tolerancia sobre floats.
- La matriz construida desde la acción sobre una base reproduce la transformación en todo vector de prueba.
- Una transformación se rechaza como no lineal cuando el property test encuentra un contraejemplo, y el contraejemplo se reporta.

## Modos de fallo numérico

Verificar linealidad numéricamente es una decisión de tolerancia. Una transformación lineal en aritmética exacta falla un test de igualdad exacta en punto flotante, así que el property test declara norma y tolerancia y justifica ambas.

## Misconceptions desarmadas

- «Una matriz es un array bidimensional.» Un array es un layout de almacenamiento; una matriz es la representación de una transformación en una base.
- «Lineal significa que el gráfico es una recta.» `f(x) = x + 1` tiene gráfico recto y no es lineal.
- «Las columnas de una matriz son solo los datos.» Son las imágenes de los vectores base, y saberlo hace derivable el producto de matrices.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 3 — Fuente primaria del desarrollo transformación-antes-que-matriz que sigue esta rama.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 8 — Fuente primaria del catálogo geométrico y los ejemplos de transformaciones.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces*, capítulos sobre transformaciones — Se usa para los enunciados estructurales de núcleo, imagen e isomorfismo.

**Conecta con:** [[linear-algebra/matrix-algebra-composition-and-inverses/index|Álgebra de Matrices, Composición e Inversas]] · [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]] · [[linear-algebra/spectra-roadmap|Spectra]]
