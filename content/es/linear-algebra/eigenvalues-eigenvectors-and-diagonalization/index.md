---
title: Autovalores, Autovectores y Diagonalización
description: Direcciones invariantes, el polinomio característico y por qué nunca es el método numérico, multiplicidad algebraica versus geométrica, matrices defectivas, power iteration y el algoritmo QR.
tags: [linear-algebra, spectral, branch-index]
order: 32
updated: 2026-07-24
featured: false
draft: false
---

# Autovalores, Autovectores y Diagonalización

## Introducción

La mayoría de los vectores son rotados por una transformación lineal. Unos pocos conservan su dirección y solo se estiran. Esas direcciones son los autovectores, los factores de estiramiento son los autovalores, y encontrarlos es encontrar el sistema de coordenadas donde la transformación es trivial.

## Por qué importa

La aplicación repetida de una matriz, el comportamiento a largo plazo de una cadena de Markov, la estabilidad de una iteración y los ejes principales de una forma cuadrática son todas preguntas de autovalores. El autovalor es lo que sobrevive a todo cambio de base, y por eso describe la transformación y no la representación.

## Modelo mental

Buscá las rectas que la transformación deja quietas. Sobre cada una de esas rectas la transformación es multiplicación por un número. Si hay suficientes rectas así como para formar una base, la transformación es diagonal en esa base y todo sobre ella se vuelve fácil.

## Preguntas que responde esta rama

- ¿Qué significa geométricamente un autovector, y por qué la definición exige un vector no nulo?
- ¿Por qué el atlas se niega a calcular autovalores desde el polinomio característico?
- ¿Qué es una matriz defectiva, y qué sale mal cuando la diagonalización es imposible?

## Alcance

La definición y su significado geométrico, rectas invariantes, el polinomio característico como teoría y su rechazo como algoritmo, multiplicidad algebraica y geométrica, diagonalización y sus condiciones, matrices defectivas, conciencia de la forma de Jordan, autovalores complejos como rotación, potencias de matrices y comportamiento asintótico, power iteration, iteración inversa y algoritmo QR.

## Fuera de alcance

Teoría completa de la forma canónica de Jordan, espectros de operadores en dimensión infinita, teoría de Perron-Frobenius más allá de una mención, y el análisis de convergencia del algoritmo QR con shifts.

## Dependencias

Coordenadas, cambio de base y similaridad, que es lo que hace legible la diagonalización. Conduce directamente al teorema espectral y a la SVD. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `the-lines-a-map-leaves-alone` — Autovectores introducidos como direcciones invariantes, con un ejemplo dibujado antes de cualquier ecuación.
- `the-eigenvalue-equation-and-why-v-must-be-non-zero` — La definición leída con cuidado, incluido por qué se excluye el vector cero y qué se rompería si no.
- `the-characteristic-polynomial-as-theory` — De dónde sale, qué demuestra, y por qué demostrar existencia no es lo mismo que calcular.
- `why-nobody-computes-eigenvalues-from-the-polynomial` — Encontrar raíces está mal condicionado; un ejemplo trabajado muestra raíces moviéndose ante una perturbación en el último dígito.
- `algebraic-and-geometric-multiplicity` — Los dos conteos, la desigualdad entre ellos, y el caso donde difieren.
- `diagonalization-and-its-conditions` — Cuándo existe una base de autovectores, y qué compra la diagonalización cuando existe.
- `defective-matrices-and-jordan-awareness` — Las matrices que no se pueden diagonalizar, con la forma de Jordan nombrada y diferida.
- `complex-eigenvalues-are-rotations` — La rotación real de dos por dos sin autovector real, y qué codifica el par complejo.
- `powers-of-matrices-and-long-run-behaviour` — Por qué domina el autovalor más grande, y qué predice eso sobre una iteración.
- `power-iteration-inverse-iteration-and-qr` — Tres algoritmos, a qué converge cada uno, y qué supuestos necesita cada uno.

## Hito de Spectra

Spectra v9. Power iteration, iteración inversa, algoritmo QR, detección de multiplicidad y manejo de matrices defectivas, con convergencia y residuo reportados en cada corrida.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Todo operador lineal sobre un espacio vectorial complejo no nulo de dimensión finita tiene un autovalor | `demostrado` | Demostrado con el argumento polinomial de Axler, que evita los determinantes por completo. |
| Autovectores de autovalores distintos son linealmente independientes | `demostrado` | Demostrado por inducción; es la razón por la que autovalores distintos garantizan diagonalizabilidad. |
| La multiplicidad geométrica es a lo sumo la algebraica | `demostrado` | Demostrado directamente, y el caso estricto exhibido con una matriz defectiva. |
| Matrices similares tienen los mismos autovalores | `demostrado` | Inmediato desde la definición de similaridad, y la razón por la que los autovalores describen la transformación. |
| La traza es la suma de los autovalores y el determinante es su producto | `demostrado` | Ambos demostrados desde el polinomio característico, con la multiplicidad contada correctamente. |
| Convergencia del algoritmo QR sin shifts | `diferido` | Genuinamente por encima del nivel donde aparece el algoritmo. Citado a Trefethen y Bau, y explícitamente no demostrado acá. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- La norma de Av menos lambda v se mantiene dentro de una tolerancia declarada para cada par calculado.
- La traza es igual a la suma de los autovalores calculados dentro de una tolerancia declarada.
- El determinante es igual al producto de los autovalores calculados dentro de una tolerancia declarada.
- Matrices similares producen los mismos autovalores dentro de una tolerancia declarada.

## Modos de fallo numérico

Los autovalores de matrices no simétricas pueden ser extremadamente sensibles a perturbaciones: un cambio en el último bit de una entrada puede mover un autovalor una cantidad gobernada por el condicionamiento del autovector. Las matrices casi defectivas son el peor caso, y Spectra exhibe una.

## Misconceptions desarmadas

- «Autovalores y valores singulares son dos nombres para lo mismo.» Coinciden solo para matrices simétricas semidefinidas positivas, y el atlas los mantiene separados en todo el resto.
- «Toda matriz se puede diagonalizar.» Las matrices defectivas existen y no son exóticas.
- «Los autovalores complejos significan que algo salió mal.» Significan que la transformación rota, que es algo perfectamente común.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 5 — Fuente primaria de la demostración de existencia sin determinantes y del tratamiento estructural.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 24 a 29 — Fuente primaria de los algoritmos numéricos y su condicionamiento.
- Gene H. Golub y Charles F. Van Loan, *Matrix Computations*, 4.ª edición, capítulo 7 — Fuente primaria de la organización práctica del cálculo de autovalores.

**Conecta con:** [[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Matrices Simétricas, Teorema Espectral y Formas Cuadráticas]] · [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordenadas, Cambio de Base y Similaridad]] · [[linear-algebra/spectra-roadmap|Spectra]]
