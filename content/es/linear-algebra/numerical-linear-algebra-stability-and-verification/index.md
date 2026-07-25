---
title: Álgebra Lineal Numérica, Estabilidad y Verificación
description: Épsilon de máquina, error hacia adelante y hacia atrás, cancelación catastrófica, normas matriciales, número de condición, estabilidad de algoritmos, matrices patológicas, tolerancias declaradas y verificación ejecutable.
tags: [linear-algebra, always-on, branch-index]
order: 37
updated: 2026-07-24
featured: false
draft: false
---

# Álgebra Lineal Numérica, Estabilidad y Verificación

## Introducción

En aritmética exacta las identidades de este atlas son verdaderas sin matices. En punto flotante son aproximaciones cuya calidad depende del algoritmo y del condicionamiento de la entrada. Esta rama está siempre activa porque toda otra rama tiene una sombra numérica.

## Por qué importa

La brecha entre la matemática y el cómputo es donde fallan los sistemas en producción. Un resultado correcto en teoría y equivocado en la práctica es peor que ningún resultado, porque parece una respuesta. Esta rama aporta el vocabulario y las mediciones que mantienen separadas las dos cosas.

## Modelo mental

El condicionamiento es una propiedad del problema: cuánto se mueve la respuesta cuando se mueve la entrada. La estabilidad es una propiedad del algoritmo: cuánto error extra introduce. El error hacia adelante es lo que te salió mal; el error regresivo es el problema cercano que realmente resolviste.

## Preguntas que responde esta rama

- ¿Cómo se elige una tolerancia, y cómo se justifica la elección en vez de tunearla hasta que el test pase?
- ¿Qué demuestra un residuo chico, y qué no demuestra?
- ¿Cuál de las identidades exactas de este atlas falla primero a medida que crece el condicionamiento, y por cuánto?

## Alcance

Punto flotante y épsilon de máquina con la representación delegada a Low-Level Atlas I, error absoluto y relativo, análisis de error hacia adelante y regresivo, cancelación catastrófica, normas matriciales e inducidas, número de condición y su estimación, estabilidad de algoritmos, matrices patológicas incluidas Hilbert y Vandermonde, elección y justificación de tolerancias, property-based testing de propiedades matemáticas, verificación diferencial contra LAPACK, demostración formal con Lean 4, reproducibilidad y reporte.

## Fuera de alcance

El layout a nivel de bits de IEEE 754, que pertenece a Low-Level Atlas I y se enlaza en vez de repetirse; el diseño de aritmética decimal para dinero, que pertenece al Payments Atlas y aparece acá solo como contraste deliberado; y análisis numérico avanzado más allá del álgebra lineal.

## Dependencias

Todas las ramas. Esta está siempre activa y aplica retroactivamente desde Spectra v0.

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `floating-point-is-not-the-real-numbers` — La brecha enunciada con precisión, con la representación delegada a Low-Level Atlas I y la propagación del error retenida acá.
- `machine-epsilon-and-what-it-bounds` — La definición, el valor en doble precisión, y exactamente qué error acota.
- `absolute-relative-forward-and-backward-error` — Cuatro mediciones, mantenidas distintas, con el caso donde cada una es la correcta para reportar.
- `catastrophic-cancellation` — Restar cantidades casi iguales, con un ejemplo trabajado que pierde todos los dígitos significativos.
- `matrix-norms-and-induced-norms` — Las normas que miden operadores en vez de vectores, y qué acota cada una.
- `the-condition-number` — La definición, la lectura geométrica, y la regla práctica de dígitos perdidos.
- `stability-of-an-algorithm` — La definición de estabilidad regresiva, y por qué es la propiedad que una librería puede prometer.
- `pathological-matrices` — Hilbert y Vandermonde, y qué hace difícil a cada una, medido sobre una familia de tamaños.
- `choosing-and-justifying-a-tolerance` — La política de tolerancias del proyecto, derivada en vez de elegida, y la regla de que una tolerancia nunca se ensancha para que pase un test.
- `verification-property-tests-oracles-and-lean` — El stack de verificación: property tests, comparación diferencial contra LAPACK, y un conjunto chico de demostraciones en Lean 4.

## Hito de Spectra

Spectra v8 y v16. El kernel numérico en v8, aplicado retroactivamente desde v0; el harness completo de verificación, el registro ejecutable de invariantes y el fragmento en Lean 4 en v16.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| El número de condición acota el error relativo hacia adelante en términos del error relativo regresivo | `demostrado` | Demostrado para el caso de sistemas lineales; esta desigualdad es la razón por la que el condicionamiento es el número que importa. |
| La sustitución triangular es regresivamente estable | `citado` | Citado a Higham, capítulo 8. El análisis completo es largo y el atlas no finge haberlo dado. |
| Householder QR es regresivamente estable | `citado` | Citado a Higham, capítulo 19, con la constante explicitada. |
| Gram-Schmidt clásico pierde ortogonalidad proporcionalmente al cuadrado del número de condición | `citado` | Citado, y medido independientemente en Spectra v6 para que se vean juntas la cota y la medición. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Ningún test compara valores de punto flotante por igualdad exacta.
- Toda comparación numérica declara tolerancia, norma usada y justificación en términos de épsilon de máquina y número de condición.
- Todo error reportado viene acompañado del número de condición de la entrada que lo produjo.
- Todo experimento es reproducible desde una seed declarada.
- Una tolerancia nunca se ensancha para que pase un test que falla; un invariante que falla se investiga.

## Modos de fallo numérico

Esta rama es el catálogo: cancelación, overflow y underflow, pérdida de ortogonalidad, condicionamiento al cuadrado por ecuaciones normales y por formar A transpuesta A, detección errónea de rango por umbral no declarado, sensibilidad de autovalores cerca de la defectividad, y definitud decidida del lado equivocado del borde de redondeo.

## Misconceptions desarmadas

- «La doble precisión alcanza, así que esto no me aplica.» Dieciséis dígitos y un número de condición de diez a la doce dejan cuatro.
- «Un residuo chico significa una respuesta exacta.» Significa estabilidad regresiva; el error hacia adelante además necesita el número de condición.
- «La librería es correcta, así que mi resultado es correcto.» Una librería regresivamente estable resuelve exactamente un problema cercano, y qué tan cercano es tu responsabilidad saberlo.
- «Las tolerancias son arbitrarias igual.» Una tolerancia derivada del épsilon de máquina y del condicionamiento no es arbitraria, y una tuneada hasta que el test pase no es una tolerancia.

## Fuentes primarias

- Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*, 2.ª edición, SIAM, 2002 — Fuente primaria de toda la rama, citada por capítulo para cada resultado de estabilidad.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, lecciones 12 a 15 — Fuente primaria de condicionamiento, estabilidad y análisis de error regresivo.
- IEEE Standard 754-2019 for Floating-Point Arithmetic — Fuente primaria del modelo aritmético; el layout de bits pertenece a Low-Level Atlas I.
- David Goldberg, «What Every Computer Scientist Should Know About Floating-Point Arithmetic», ACM Computing Surveys, 1991 — Fuente primaria de la lectura ingenieril del error de punto flotante.
- Documentación de LAPACK y BLAS — Se usa como oráculo de verificación diferencial y como estudio de caso de implementación real, siempre declarado como tal.

**Conecta con:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]] · [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]] · [[linear-algebra/spectra-roadmap|Spectra]]
