---
title: Conjuntos, Funciones, Relaciones y Estructura
description: Funciones con dominio y codominio explícitos, inyectividad y sobreyectividad, composición e inversas, relaciones de equivalencia, y la teoría mínima de grupos y campos que hace que los escalares se comporten.
tags: [linear-algebra, language, branch-index]
order: 21
updated: 2026-07-24
featured: false
draft: false
---

# Conjuntos, Funciones, Relaciones y Estructura

## Introducción

Antes de poder definir un espacio vectorial tienen que existir tres cosas: un conjunto de donde sacar elementos, una noción de función con dominio y codominio explícitos, y un campo de escalares que se comporte lo bastante bien como para que el álgebra funcione.

## Por qué importa

La mitad de la confusión en álgebra lineal viene de funciones mal planteadas. Una transformación lineal es una función; núcleo e imagen son la preimagen del cero y la imagen del dominio; un isomorfismo es una biyección que respeta la estructura. Nada de eso está disponible para quien cree que una función es una fórmula.

## Modelo mental

Una función es una regla junto con su dominio y su codominio, y cambiar cualquiera de los dos cambia la función. Una estructura es un conjunto más operaciones más las leyes que esas operaciones obedecen. Los escalares forman un campo porque los axiomas de espacio vectorial necesitan división para que las coordenadas funcionen.

## Preguntas que responde esta rama

- ¿Por qué el codominio es parte de la función y no una nota al pie?
- ¿Qué te da exactamente un campo que un anillo no, y dónde lo necesita el álgebra lineal?
- ¿Cuándo una relación de equivalencia es la herramienta correcta, y qué representa el cociente que induce?

## Alcance

Conjuntos y sus operaciones, funciones con dominio y codominio explícitos, imagen y preimagen, inyectividad, sobreyectividad, biyectividad, composición, inversas, relaciones de equivalencia y clases, particiones, cardinalidad básica, qué es una estructura algebraica, grupos, campos, y por qué los escalares de un espacio vectorial deben formar un campo.

## Fuera de alcance

Teoría de categorías, propiedades universales, teoría de anillos y módulos más allá de la frase necesaria para ubicar a los campos, y los fundamentos conjuntistas del infinito. Categorías y teoría de tipos pertenecen a un posible Mathematics Atlas IV.

## Dependencias

Lenguaje matemático, notación y demostración. Alimenta directamente a espacios vectoriales, donde los axiomas son axiomas de campo más condiciones de compatibilidad. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `sets-operations-and-the-notation-you-will-reuse` — Unión, intersección, complemento, producto, y la notación de índices que el resto del atlas asume.
- `a-function-is-not-a-formula` — Dominio y codominio son parte del objeto; cambiarlos cambia la función, con consecuencias sobre núcleo e imagen.
- `image-preimage-and-why-both-matter` — La preimagen es la herramienta que define núcleos; la imagen es la que define el rango.
- `injective-surjective-bijective` — Tres propiedades independientes, sus negaciones, y cómo se demuestra cada una.
- `composition-inverses-and-when-an-inverse-exists` — Inversas por izquierda, por derecha, bilaterales, y por qué al álgebra lineal le importa la diferencia.
- `equivalence-relations-and-quotients` — Un mismo objeto, muchos representantes. La idea que después hace legibles las clases de similaridad y los espacios cociente.
- `what-an-algebraic-structure-is` — Un conjunto, operaciones y leyes. Cómo leer una lista de axiomas sin que te intimide.
- `fields-and-why-scalars-need-division` — Los axiomas de campo, el fracaso de los enteros como escalares, y dónde entra realmente la división en álgebra lineal.

## Hito de Spectra

Spectra v0. La abstracción de campo, una implementación exacta con racionales y otra en punto flotante, ambas satisfaciendo la misma interfaz y ambas testeadas contra las mismas leyes.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Una función tiene inversa bilateral si y solo si es biyectiva | `demostrado` | Ambas direcciones demostradas directamente; es la plantilla de los resultados de invertibilidad que siguen. |
| La composición de inyecciones es inyectiva, y la de sobreyecciones es sobreyectiva | `demostrado` | Demostraciones directas cortas, usadas como primeros ejercicios de la disciplina de demostración del atlas. |
| Una relación de equivalencia induce una partición, y recíprocamente | `demostrado` | Demostrado en ambas direcciones; la maquinaria reaparece en las clases de similaridad. |
| Todo campo carece de divisores de cero | `demostrado` | Directo desde la existencia de inversos multiplicativos; explica por qué la eliminación puede dividir por un pivote. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Las leyes de campo valen exactamente sobre la implementación racional y se verifican con property tests.
- La aritmética de punto flotante satisface las leyes de campo solo aproximadamente, y el atlas registra qué ley falla primero y por cuánto.
- La composición de funciones es asociativa, y la implementación se testea para eso en vez de asumirlo.

## Modos de fallo numérico

El punto flotante no es un campo. La suma no es asociativa, la multiplicación no distribuye exactamente sobre la suma, y no hay inverso multiplicativo exacto para la mayoría de los elementos. Esta rama es donde ese hecho se mide por primera vez en vez de solo enunciarse.

## Misconceptions desarmadas

- «Una función es su fórmula.» Dos funciones con la misma fórmula y distinto codominio son funciones distintas, y la sobreyectividad depende del codominio.
- «`double` es un campo, más o menos.» No lo es, y el atlas mide la brecha en vez de saludarla de lejos.
- «Biyectiva significa invertible en el código.» Ser invertible como función matemática no dice nada sobre invertibilidad numérica.

## Fuentes primarias

- Richard Hammack, *Book of Proof*, 3.ª edición, capítulos de conjuntos, funciones y relaciones — Fuente primaria del material de funciones y relaciones.
- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, Springer, 2024, capítulo 1 — Fuente primaria de los prerrequisitos de campo enunciados exactamente como los necesita el álgebra lineal.
- Kenneth Hoffman y Ray Kunze, *Linear Algebra*, 2.ª edición, capítulo 1 — Se usa para rigor adicional sobre campos y como segunda convención notacional para contrastar.

**Conecta con:** [[linear-algebra/mathematical-language-notation-and-proof/index|Lenguaje Matemático, Notación y Demostración]] · [[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectores, Espacios Vectoriales y Axiomas]] · [[linear-algebra/spectra-roadmap|Spectra]]
