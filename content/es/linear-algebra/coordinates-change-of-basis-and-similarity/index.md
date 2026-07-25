---
title: Coordenadas, Cambio de Base y Similaridad
description: La idea más subestimada del área: un objeto, muchas representaciones. Matrices de cambio de base, su invertibilidad, similaridad, y los invariantes que sobreviven a un cambio de coordenadas.
tags: [linear-algebra, spaces, branch-index]
order: 24
updated: 2026-07-24
featured: false
draft: false
---

# Coordenadas, Cambio de Base y Similaridad

## Introducción

El mismo vector tiene coordenadas distintas en bases distintas, y la misma transformación lineal tiene matrices distintas. El cambio de base es el diccionario entre representaciones, y es la idea más subestimada del área.

## Por qué importa

La diagonalización es un cambio de base. El análisis de componentes principales es un cambio de base. El teorema espectral dice que una matriz simétrica se vuelve diagonal en la base ortonormal correcta. Todos esos resultados son ilegibles hasta que el cambio de base sea automático.

## Modelo mental

Un vector es un hecho. Sus coordenadas son una descripción de ese hecho en un idioma elegido. El cambio de base traduce entre idiomas; la similaridad es cómo se ve la matriz de una transformación después de traducir.

## Preguntas que responde esta rama

- Si cambian las coordenadas, ¿qué quedó exactamente igual?
- ¿Por qué una matriz de cambio de base es siempre invertible?
- ¿Qué propiedades de una matriz son propiedades de la transformación y cuáles son artefactos de la base?

## Alcance

Vectores de coordenadas, la matriz de cambio de base y su construcción, invertibilidad del cambio de base, la misma transformación representada en bases distintas, la relación de similaridad, invariantes bajo similaridad incluyendo traza, determinante, rango y polinomio característico, y por qué esta idea es la clave de la diagonalización.

## Fuera de alcance

Reglas de transformación tensorial, covarianza y contravarianza como formalismo, y geometría diferencial. La distinción se señala donde causaría confusión y se deja ahí.

## Dependencias

Span, independencia, base y dimensión. Es el prerrequisito para leer diagonalización y teorema espectral como algo distinto de una fórmula. Todo lo de acá se lee además a través de [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|la rama numérica siempre activa]].

## Roadmap de notas candidatas

Notas atómicas planificadas. Son entradas de roadmap, no archivos: nada se escribe hasta que se pueda escribir bien.

- `coordinates-are-not-the-vector` — Un vector, tres bases, tres listas de coordenadas distintas, y el invariante que sobrevive a las tres.
- `building-the-change-of-basis-matrix` — Construida desde la acción sobre los vectores base en vez de memorizada, con la convención de columnas declarada explícitamente.
- `why-change-of-basis-is-invertible` — Demostrado en vez de afirmado, y conectado con los resultados sobre biyecciones.
- `one-map-many-matrices` — La misma transformación escrita en varias bases, con la geometría fija y los números cambiando.
- `similarity-as-a-change-of-viewpoint` — Similaridad definida, mostrada como relación de equivalencia, y leída como igualdad salvo renombre.
- `invariants-under-similarity` — Traza, determinante, rango y polinomio característico: qué sobrevive a la traducción, y por qué eso los hace significativos.
- `choosing-a-basis-that-simplifies-the-problem` — La movida estratégica que sostiene diagonalización, PCA y SVD, aislada antes de que lleguen esos temas.
- `basis-mismatch-as-a-class-of-bug` — Un modo de fallo de software: dos módulos que coinciden en los números y no en lo que los números significan.

## Hito de Spectra

Spectra v1 y v2. Matrices de cambio de base en v1; en v2 la capa de representación rechaza cualquier matriz cuya base no esté declarada, lo que convierte la tesis central en un error de tipos.

## Teoremas clave

Todo enunciado carga un estado de demostración. `demostrado` significa que la demostración está escrita acá; `citado` significa que se usa con referencia exacta a fuente primaria; `diferido` significa que la demostración excede genuinamente el nivel donde aparece el resultado, y el atlas lo dice en vez de fingir.

| Enunciado | Estado | Nota |
|---|---|---|
| Una matriz de cambio de base es invertible | `demostrado` | Demostrado desde el hecho de que ambas bases generan el espacio. |
| La similaridad es una relación de equivalencia | `demostrado` | Reflexiva, simétrica y transitiva, demostrado directamente. |
| Matrices similares comparten traza, determinante, rango y polinomio característico | `demostrado` | Cada uno demostrado por separado; juntos definen qué significa ser propiedad de la transformación. |

## Invariantes iniciales

Afirmaciones ejecutables. Cada una se convierte en un property test de Spectra, y cada una numérica declara norma y tolerancia.

- Convertir un vector a coordenadas y volver devuelve el original exactamente sobre los racionales.
- La matriz de cambio de base de B a C es la inversa de la de C a B.
- La misma transformación representada en dos bases produce matrices similares, verificado numéricamente dentro de una tolerancia declarada.
- Toda matriz sin base declarada es rechazada por la capa de representación.

## Modos de fallo numérico

Componer muchos cambios de base multiplica el condicionamiento. Una base mal condicionada amplifica el error en cada round-trip, y el atlas mide la deriva sobre conversiones repetidas en vez de asumirla nula.

## Misconceptions desarmadas

- «Las coordenadas son el vector.» Son una descripción relativa a una elección.
- «El cambio de base es multiplicar por alguna matriz.» Es una matriz específica determinada por dos bases, y equivocar su dirección es el error más común del área.
- «Las matrices similares son iguales después de simplificar.» Representan la misma transformación y en general no son iguales.

## Fuentes primarias

- Sheldon Axler, *Linear Algebra Done Right*, 4.ª edición, capítulo 3 — Fuente primaria del tratamiento operator-first de representación y similaridad.
- Kenneth Hoffman y Ray Kunze, *Linear Algebra*, 2.ª edición, capítulo 3 — Fuente primaria del formalismo explícito de cambio de base y sus convenciones de índices.
- Gilbert Strang, notas del curso MIT 18.06 — Se usa para los ejemplos concretos trabajados y la intuición de la column picture.

**Conecta con:** [[linear-algebra/linear-maps-and-their-matrices/index|Transformaciones Lineales y sus Matrices]] · [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]] · [[linear-algebra/spectra-roadmap|Spectra]]
