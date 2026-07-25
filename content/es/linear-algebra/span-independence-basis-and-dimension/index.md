---
title: Span, Independencia, Base y Dimensión
description: Combinación lineal, span, dependencia, los teoremas de base y dimensión, vectores de coordenadas, extensión y reducción a base, y por qué la base canónica es una convención y no un privilegio.
tags: [linear-algebra, spaces, branch-index]
order: 23
updated: 2026-07-24
featured: false
draft: false
---

# Span, Independencia, Base y Dimensión

## Introducción

Una base es el conjunto más chico de direcciones que todavía alcanza todo el espacio. La dimensión es cuántas direcciones hacen falta, y que ese número no dependa de la base elegida es un teorema, no una observación.

## Por qué importa

Las coordenadas solo existen una vez fijada una base. Rango, nulidad, rango numérico, componentes principales y la cantidad de features independientes de un dataset son la misma pregunta hecha con vocabularios distintos: ¿cuántas direcciones hay realmente?

## Modelo mental

El span es todo lo que podés construir combinando. La independencia es la ausencia de redundancia. Una base es span más independencia: alcanza para llegar a todo, sin nada de sobra.

## Preguntas que responde esta rama

- ¿Por qué toda base del mismo espacio tiene la misma cantidad de elementos?
- ¿Cómo se decide si un conjunto es independiente, y en qué se convierte esa respuesta en punto flotante?
- ¿Por qué la base canónica es una convención y no un objeto distinguido?

## Alcance

Combinaciones lineales, span como el subespacio contenedor más chico, dependencia e independencia, lema de intercambio de Steinitz, existencia de base en dimensión finita, teorema de la dimensión, vectores de coordenadas, extensión de un conjunto independiente a una base, reducción de un generador a una base, y conciencia de bases en dimensión infinita.

## Fuera de alcance

Bases de Hamel en dimensión infinita, lema de Zorn y axioma de elección, bases de Schauder y análisis funcional. Se mencionan para que se sepa que la restricción a dimensión finita es real, y después se dejan tranquilas.

## Dependencias

Vectores, espacios vectoriales y axiomas. Es prerrequisito directo de coordenadas y cambio de base, e indirecto de todo lo demás. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `linear-combination-and-span` — El span definido como el conjunto de todas las combinaciones y demostrado como el subespacio más chico que contiene a los generadores.
- `independence-as-the-absence-of-redundancy` — La independencia enunciada como propiedad de unicidad de la representación y no como test de determinante.
- `the-exchange-lemma` — El motor técnico detrás del teorema de la dimensión, demostrado con cuidado porque todo lo que sigue se apoya ahí.
- `every-basis-has-the-same-size` — El teorema de la dimensión, y por qué el resultado es lo bastante sorprendente como para merecer demostración.
- `coordinates-relative-to-a-basis` — El isomorfismo entre un espacio de dimensión n y el espacio de coordenadas, y qué preserva y qué no.
- `the-standard-basis-is-not-special` — Por qué e1 a en son cómodos y no privilegiados, y qué cambia cuando dejás de tratarlos como default.
- `extending-and-reducing-to-a-basis` — Dos procedimientos constructivos, implementados, con sus elecciones hechas explícitas.
- `numerical-independence-needs-a-tolerance` — Dónde se separan la independencia exacta y la calculada, y por qué un umbral es una decisión de modelado.
- `infinite-dimensional-bases-awareness` — Qué deja de funcionar sin dimensión finita, dicho con honestidad y después dejado de lado.

## Hito de Spectra

Spectra v1. Span, test de independencia, extracción de base, dimensión, vectores de coordenadas y matrices de cambio de base, con backends exacto y de punto flotante detrás de una sola interfaz.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Lema de intercambio de Steinitz | `demostrado` | Demostrado por completo; es la maquinaria que hace funcionar el teorema de la dimensión. |
| Toda base de un espacio de dimensión finita tiene la misma cantidad de elementos | `demostrado` | Demostrado desde el lema de intercambio. Es el teorema que hace que la dimensión esté bien definida. |
| Cualesquiera n+1 vectores en un espacio de dimensión n son dependientes | `demostrado` | Corolario inmediato, y el primer resultado que ejercitan los property tests. |
| Las coordenadas respecto de una base son únicas | `demostrado` | Demostración de unicidad; sin ella los vectores de coordenadas no están bien definidos. |
| Todo generador contiene una base y todo conjunto independiente se extiende a una | `demostrado` | Ambas constructivas, y ambas implementadas en v1. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Las coordenadas hacen round-trip exacto sobre la implementación racional: coordenadas y después reconstrucción devuelve el vector original.
- Una base de un espacio de dimensión n tiene exactamente n elementos.
- Cualesquiera n+1 vectores en un espacio de dimensión n se reportan como dependientes.
- Una matriz de cambio de base es invertible, y su inversa es el cambio de base en la otra dirección.

## Modos de fallo numérico

Testear independencia en punto flotante es una decisión de rango disfrazada. Vectores casi dependientes se reportan independientes si el umbral de pivote es muy chico y dependientes si es muy grande, y ninguna respuesta está equivocada sin una tolerancia declarada.

## Misconceptions desarmadas

- «Independencia significa que ningún vector es múltiplo de otro.» Eso es independencia de a pares, que es estrictamente más débil.
- «La base canónica es la verdadera y las otras son transformaciones de ella.» Ninguna base está distinguida por los axiomas.
- «Testear independencia es exacto.» Es exacto sobre los racionales y una decisión de tolerancia sobre floats.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 2 — Fuente primaria de span, independencia, base y teorema de la dimensión sin determinantes.
- Gilbert Strang, *Introduction to Linear Algebra*, 6.ª edición, capítulo 3 — Fuente primaria de la lectura concreta por espacio columna del mismo material.
- Lloyd N. Trefethen y David Bau III, *Numerical Linear Algebra*, SIAM, 1997, lecciones 4 a 6 — Fuente primaria de la versión numérica de la pregunta de independencia.

**Conecta con:** [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordenadas, Cambio de Base y Similaridad]] · [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]] · [[linear-algebra/spectra-roadmap|Spectra]]
