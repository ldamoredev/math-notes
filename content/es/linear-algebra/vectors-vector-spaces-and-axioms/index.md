---
title: Vectores, Espacios Vectoriales y Axiomas
description: Los ocho axiomas, qué se rompe al quitar cada uno, subespacios, y los espacios no obvios —polinomios, funciones, matrices, sucesiones— que demuestran que un vector no es una lista de números.
tags: [linear-algebra, spaces, branch-index]
order: 22
updated: 2026-07-24
featured: false
draft: false
---

# Vectores, Espacios Vectoriales y Axiomas

## Introducción

Un vector no es una lista de números. Una lista de números es una representación posible de un vector una vez elegida una base. El objeto en sí es un elemento de un conjunto cerrado bajo suma y multiplicación por escalar, que obedece ocho axiomas.

## Por qué importa

Todo resultado de este atlas se demuestra desde los axiomas, lo que significa que todo resultado aplica a todo espacio que los satisfaga: polinomios, funciones, matrices, sucesiones y señales, no solo flechas en el plano. Esa generalidad es toda la ganancia de la abstracción, y es invisible para quien cree que los vectores son arrays.

## Modelo mental

Tomá un conjunto. Decí qué significa sumar dos elementos y escalar uno. Si valen los ocho axiomas, aplica todo lo que sabe el álgebra lineal, y nada más sobre los elementos importa.

## Preguntas que responde esta rama

- ¿Qué problema hace que estos ocho axiomas sean los correctos, y no siete o nueve?
- ¿Qué se rompe concretamente si sacás un solo axioma?
- ¿Por qué tratar a un vector como lista de números deja de funcionar apenas cambiás de base?

## Alcance

La visión de flecha, la de lista y la abstracta, y por qué se necesitan las tres; los ocho axiomas y un fallo concreto por cada remoción; subespacios y el test de subespacio; espacios no obvios incluyendo polinomios, funciones reales, matrices y sucesiones infinitas; espacios sobre campos distintos; sumas directas; y conciencia de espacios cociente.

## Fuera de alcance

Análisis en dimensión infinita, espacios normados y de Banach como materia, topología y medida. Las normas aparecen después como estructura agregada, no como parte de la definición de espacio vectorial.

## Dependencias

Conjuntos, funciones, relaciones y estructura, por los axiomas de campo. Precede a base y dimensión, que no se pueden enunciar sin ella. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `why-a-vector-is-not-a-list-of-numbers` — La misconception central del área, desarmada con un cambio de base concreto donde la lista cambia y el vector no.
- `the-problem-that-forces-the-axioms` — Derivar la lista de axiomas desde lo que hace falta para resolver sistemas y combinar soluciones, en vez de recibirla como decreto.
- `the-eight-axioms-one-at-a-time` — Cada axioma enunciado, motivado, y después removido para ver exactamente qué teorema se derrumba.
- `subspaces-and-the-three-line-test` — Por qué no vacío, cerrado bajo suma y cerrado bajo escalado alcanza, y por qué el vector cero es la trampa habitual.
- `polynomials-as-a-vector-space` — El primer espacio donde el dibujo de flechas es inútil y los axiomas siguen entregando todo.
- `functions-matrices-and-sequences-as-vectors` — Tres espacios más que comparten todos los teoremas con el plano, y qué le compra eso a un ingeniero.
- `spaces-over-different-fields` — Racionales, reales y complejos como escalares, y por qué la elección cambia qué teoremas están disponibles.
- `direct-sums-and-decomposition` — Partir un espacio en piezas independientes, la idea que después hace útiles a los autoespacios.
- `quotient-spaces-awareness` — Qué es un espacio cociente y por qué el atlas lo menciona sin desarrollarlo.

## Hito de Spectra

Spectra v0. Un tipo vector genérico sobre una abstracción de campo, los ocho axiomas como property tests sobre racionales exactos y sobre floats, y al menos un espacio implementado que no sea R^n.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| El vector cero es único | `demostrado` | Una demostración corta de unicidad, usada como primer ejemplo trabajado de esa técnica en el atlas. |
| El inverso aditivo de un vector es único | `demostrado` | La misma técnica, reusada de inmediato para que el patrón quede. |
| El escalar cero por cualquier vector da el vector cero | `demostrado` | Un resultado que parece notación y no lo es: hay que derivarlo, y la derivación muestra a los axiomas trabajando. |
| Un subconjunto no vacío cerrado bajo suma y escalado es un subespacio | `demostrado` | El test de subespacio, demostrado y después usado constantemente. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Asociatividad, conmutatividad, identidad e inverso valen exactamente sobre la implementación racional.
- La distributividad vale exactamente sobre la implementación racional.
- La suma en punto flotante viola la asociatividad, y el atlas exhibe una terna concreta donde eso ocurre.
- Una incompatibilidad de dimensiones es un error de tipo o un error explícito en runtime, nunca un broadcast silencioso.

## Modos de fallo numérico

La suma en punto flotante no es asociativa, así que `(a+b)+c` y `a+(b+c)` pueden diferir. La cancelación entre magnitudes casi iguales destruye dígitos significativos. Ambas se demuestran en v0 con valores concretos en vez de describirse en abstracto.

## Misconceptions desarmadas

- «Un vector es una lista de números.» La lista es una representación en una base elegida; el vector es el elemento.
- «Un vector es una flecha con magnitud y dirección.» Cierto en el plano, inútil para un espacio de polinomios, y los axiomas cubren los dos.
- «Los axiomas son burocracia arbitraria.» Sacar cualquiera de ellos rompe un teorema específico, y el atlas muestra cuál.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, Springer, 2024, capítulo 1 — Fuente primaria del tratamiento abstracto y libre de determinantes que sigue esta rama.
- Paul R. Halmos, *Finite-Dimensional Vector Spaces*, 2.ª edición, Springer, 1974 — Fuente primaria del desarrollo axiomático y de sus ejemplos de espacios no obvios.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, Wellesley-Cambridge Press, 2023, capítulo 3 — Se usa como contrapeso concreto y geométrico al tratamiento abstracto.

**Conecta con:** [[linear-algebra/span-independence-basis-and-dimension/index|Span, Independencia, Base y Dimensión]] · [[linear-algebra/sets-functions-relations-and-structure/index|Conjuntos, Funciones, Relaciones y Estructura]] · [[linear-algebra/spectra-roadmap|Spectra]]
