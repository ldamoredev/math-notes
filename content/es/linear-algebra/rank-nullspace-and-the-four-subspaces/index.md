---
title: Rango, Núcleo y los Cuatro Subespacios
description: Rango y nulidad, espacio columna, espacio fila, núcleo, núcleo izquierdo, sus relaciones de ortogonalidad, el teorema fundamental del álgebra lineal, y por qué el rango numérico depende de una tolerancia declarada.
tags: [linear-algebra, structure, branch-index]
order: 28
updated: 2026-07-24
featured: false
draft: false
---

# Rango, Núcleo y los Cuatro Subespacios

## Introducción

Una transformación lineal desde un espacio de dimensión n parte tanto su dominio como su codominio en dos subespacios cada uno. Esos cuatro subespacios, sus dimensiones y sus relaciones de ortogonalidad, son la descripción estructural completa de la transformación.

## Por qué importa

El rango es la respuesta honesta a cuánta información carga una matriz. Si un sistema es resoluble, si un problema de mínimos cuadrados está determinado, cuántas componentes principales tiene realmente un dataset y si un modelo está sobreparametrizado son todas preguntas de rango.

## Modelo mental

El dominio se parte en las direcciones que sobreviven y las que se aniquilan. El codominio se parte en lo alcanzable y lo no alcanzable. El rango cuenta las direcciones que sobreviven, y la partición es ortogonal una vez que existe un producto interno.

## Preguntas que responde esta rama

- ¿Por qué rango más nulidad debe dar la cantidad de columnas, y no algo que dependa de la matriz?
- ¿Por qué el espacio fila es ortogonal al núcleo, y qué significa eso para el conjunto solución?
- ¿Qué es el rango numérico, y por qué no se puede definir sin una tolerancia?

## Alcance

Rango y nulidad, cálculo de una base del núcleo, espacio columna, espacio fila, núcleo izquierdo, teorema rango-nulidad, las relaciones de ortogonalidad entre los cuatro subespacios, el teorema fundamental del álgebra lineal, la solución general de un sistema como particular más homogénea, y rango numérico vía valores singulares o umbrales de pivote.

## Fuera de alcance

Rango sobre anillos y módulos, teoría de matroides, y la lectura desde geometría algebraica de las variedades determinantales.

## Dependencias

Sistemas lineales, eliminación y factorización para el cálculo; transformaciones lineales para el significado. La ortogonalidad se refina después, una vez que existen los productos internos. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `rank-as-the-number-of-surviving-directions` — El rango definido por la imagen y no por conteo de pivotes, y después mostrado coincidente con el conteo de pivotes.
- `the-nullspace-and-what-it-explains` — El núcleo como la ambigüedad de una solución, y su base leída desde la forma escalonada.
- `rank-nullity-proved` — El teorema demostrado con un argumento de extensión de base, no por reducción por filas.
- `row-space-equals-column-space-dimension` — El resultado de que el rango fila iguala al rango columna, que es sorprendente y merece su demostración.
- `the-left-nullspace-and-unsolvability` — El subespacio que te dice exactamente qué lados derechos son imposibles.
- `the-four-subspaces-and-their-angles` — El cuadro completo de ortogonalidad, enunciado una vez disponible un producto interno.
- `particular-plus-homogeneous` — La estructura de todo conjunto solución, y por qué los solvers deberían exponerla.
- `numerical-rank-is-a-tolerance-decision` — Dónde se separan el rango exacto y el calculado, con el umbral como parámetro explícito.

## Hito de Spectra

Spectra v4. Forma escalonada reducida, rango, base del núcleo, los cuatro subespacios, y una rutina de rango cuya tolerancia es un argumento obligatorio en vez de una constante escondida.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Teorema rango-nulidad | `demostrado` | Demostrado extendiendo una base del núcleo a una base del dominio. |
| El rango fila es igual al rango columna | `demostrado` | Demostrado directamente; el resultado no es obvio y el atlas no finge que lo sea. |
| El espacio fila es el complemento ortogonal del núcleo | `demostrado` | Demostrado una vez disponibles los productos internos, y usado para caracterizar la solución de norma mínima. |
| El espacio columna es el complemento ortogonal del núcleo izquierdo | `demostrado` | El mismo argumento aplicado a la transpuesta. |
| Ax = b es resoluble exactamente cuando b está en el espacio columna | `demostrado` | Una reformulación que convierte la resolubilidad en una pregunta de pertenencia a un subespacio. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- rango más nulidad es igual a la cantidad de columnas.
- Todo vector de la base del núcleo satisface Ax = 0 dentro de una tolerancia declarada.
- Los vectores del espacio fila son ortogonales a los del núcleo dentro de una tolerancia declarada.
- El rango numérico se reporta junto con la tolerancia que lo produjo, y cambiar la tolerancia cambia el rango reportado.

## Modos de fallo numérico

Un rango calculado con tests de cero exacto sobre pivotes en punto flotante no significa nada. Una matriz casi deficiente de rango reporta rango completo, y la solución resultante queda dominada por ruido. El rango determinado por valores singulares con umbral declarado es la versión honesta.

## Misconceptions desarmadas

- «El rango es la cantidad de filas no nulas después de eliminar.» Eso es un procedimiento, y en punto flotante el procedimiento necesita un umbral.
- «Rango completo significa bien condicionada.» Una matriz puede tener rango completo y número de condición del orden de diez a la doce.
- «El núcleo es solo el vector cero para casi toda matriz.» Para cualquier matriz con más columnas que filas no lo es, y ese caso es el habitual en trabajo con datos.

## Fuentes primarias

- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 4, y MIT 18.06 — Fuente primaria del encuadre de los cuatro subespacios, que es la contribución característica de Strang.
- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 3 — Fuente primaria de la demostración de rango-nulidad por extensión de base.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lección 5 — Fuente primaria del rango numérico y su dependencia de un umbral.

**Conecta con:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]] · [[linear-algebra/projections-least-squares-and-qr/index|Proyecciones, Mínimos Cuadrados y QR]] · [[linear-algebra/spectra-roadmap|Spectra]]
