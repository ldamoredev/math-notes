---
title: Registro de teoremas
description: Todo teorema que el atlas enuncia, con estado de demostración explícito: demostrado acá, citado a fuente primaria, o deliberadamente diferido.
tags: [linear-algebra, registry, theorems]
order: 4
updated: 2026-07-24
featured: false
draft: false
---

# Registro de teoremas

Un teorema sin estado de demostración no es un teorema en este atlas. Este registro se genera desde los índices de rama, así que no puede desviarse de ellos. Existen tres estados y ninguno más:

- `demostrado` — la demostración está escrita en el atlas, con cada hipótesis nombrada y la estrategia explicada.
- `citado` — el resultado se usa con referencia exacta a fuente primaria: autor, obra, edición, capítulo.
- `diferido` — la demostración excede genuinamente el nivel donde aparece el resultado. El atlas lo dice, nombra la fuente, y nunca finge que el resultado se estableció acá.

**Total:** 79 — `citado` 9 · `demostrado` 69 · `diferido` 1

## Lenguaje Matemático, Notación y Demostración

| Enunciado | Estado | Nota |
|---|---|---|
| Negación de un enunciado cuantificado | `demostrado` | La negación de `para todo x, P(x)` es `existe x con no P(x)`, y simétricamente. Se demuestra directamente desde las definiciones. |
| Principio de inducción matemática | `citado` | Se toma como propiedad de los números naturales, citada a fuente primaria en vez de derivada, porque derivarla exige una axiomatización que pertenece a otro lado. |
| Equivalencia con la contrapositiva | `demostrado` | `P implica Q` y `no Q implica no P` tienen la misma tabla de verdad; se demuestra exhaustivamente. |

[[linear-algebra/mathematical-language-notation-and-proof/index|Lenguaje Matemático, Notación y Demostración]]

## Conjuntos, Funciones, Relaciones y Estructura

| Enunciado | Estado | Nota |
|---|---|---|
| Una función tiene inversa bilateral si y solo si es biyectiva | `demostrado` | Ambas direcciones demostradas directamente; es la plantilla de los resultados de invertibilidad que siguen. |
| La composición de inyecciones es inyectiva, y la de sobreyecciones es sobreyectiva | `demostrado` | Demostraciones directas cortas, usadas como primeros ejercicios de la disciplina de demostración del atlas. |
| Una relación de equivalencia induce una partición, y recíprocamente | `demostrado` | Demostrado en ambas direcciones; la maquinaria reaparece en las clases de similaridad. |
| Todo campo carece de divisores de cero | `demostrado` | Directo desde la existencia de inversos multiplicativos; explica por qué la eliminación puede dividir por un pivote. |

[[linear-algebra/sets-functions-relations-and-structure/index|Conjuntos, Funciones, Relaciones y Estructura]]

## Vectores, Espacios Vectoriales y Axiomas

| Enunciado | Estado | Nota |
|---|---|---|
| El vector cero es único | `demostrado` | Una demostración corta de unicidad, usada como primer ejemplo trabajado de esa técnica en el atlas. |
| El inverso aditivo de un vector es único | `demostrado` | La misma técnica, reusada de inmediato para que el patrón quede. |
| El escalar cero por cualquier vector da el vector cero | `demostrado` | Un resultado que parece notación y no lo es: hay que derivarlo, y la derivación muestra a los axiomas trabajando. |
| Un subconjunto no vacío cerrado bajo suma y escalado es un subespacio | `demostrado` | El test de subespacio, demostrado y después usado constantemente. |

[[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectores, Espacios Vectoriales y Axiomas]]

## Span, Independencia, Base y Dimensión

| Enunciado | Estado | Nota |
|---|---|---|
| Lema de intercambio de Steinitz | `demostrado` | Demostrado por completo; es la maquinaria que hace funcionar el teorema de la dimensión. |
| Toda base de un espacio de dimensión finita tiene la misma cantidad de elementos | `demostrado` | Demostrado desde el lema de intercambio. Es el teorema que hace que la dimensión esté bien definida. |
| Cualesquiera n+1 vectores en un espacio de dimensión n son dependientes | `demostrado` | Corolario inmediato, y el primer resultado que ejercitan los property tests. |
| Las coordenadas respecto de una base son únicas | `demostrado` | Demostración de unicidad; sin ella los vectores de coordenadas no están bien definidos. |
| Todo generador contiene una base y todo conjunto independiente se extiende a una | `demostrado` | Ambas constructivas, y ambas implementadas en v1. |

[[linear-algebra/span-independence-basis-and-dimension/index|Span, Independencia, Base y Dimensión]]

## Coordenadas, Cambio de Base y Similaridad

| Enunciado | Estado | Nota |
|---|---|---|
| Una matriz de cambio de base es invertible | `demostrado` | Demostrado desde el hecho de que ambas bases generan el espacio. |
| La similaridad es una relación de equivalencia | `demostrado` | Reflexiva, simétrica y transitiva, demostrado directamente. |
| Matrices similares comparten traza, determinante, rango y polinomio característico | `demostrado` | Cada uno demostrado por separado; juntos definen qué significa ser propiedad de la transformación. |

[[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordenadas, Cambio de Base y Similaridad]]

## Transformaciones Lineales y sus Matrices

| Enunciado | Estado | Nota |
|---|---|---|
| Una transformación lineal queda determinada por sus valores sobre una base | `demostrado` | Existencia y unicidad demostradas; es lo que hace posible una representación matricial. |
| El núcleo y la imagen son subespacios | `demostrado` | Dos aplicaciones del test de subespacio. |
| Una transformación lineal es inyectiva si y solo si su núcleo es trivial | `demostrado` | Demostrado en ambas direcciones y usado constantemente después. |
| Entre espacios de la misma dimensión finita, inyectiva equivale a sobreyectiva | `demostrado` | Un resultado de dimensión finita sin análogo infinito-dimensional, y el atlas lo dice. |

[[linear-algebra/linear-maps-and-their-matrices/index|Transformaciones Lineales y sus Matrices]]

## Álgebra de Matrices, Composición e Inversas

| Enunciado | Estado | Nota |
|---|---|---|
| La matriz de una composición es el producto de las matrices | `demostrado` | Derivado en vez de afirmado; esa derivación es el punto de la rama. |
| El producto de matrices es asociativo | `demostrado` | Demostrado vía composición de funciones, lo que lo convierte en un argumento de una línea en vez de un cálculo de índices. |
| Una matriz cuadrada tiene inversa bilateral si y solo si es invertible como transformación | `demostrado` | Conecta el enunciado matricial con el resultado sobre biyecciones. |
| La transpuesta satisface la propiedad de adjunta respecto del producto interno | `demostrado` | Enunciado y demostrado para el caso real; se señala el caso complejo conjugado. |
| (AB) transpuesta es igual a B transpuesta por A transpuesta | `demostrado` | Demostrado desde la propiedad de adjunta y no por manipulación de índices. |

[[linear-algebra/matrix-algebra-composition-and-inverses/index|Álgebra de Matrices, Composición e Inversas]]

## Sistemas Lineales, Eliminación y Factorización

| Enunciado | Estado | Nota |
|---|---|---|
| Las operaciones de fila preservan el conjunto solución | `demostrado` | Demostrado exhibiendo la inversa de cada operación elemental. |
| Toda matriz tiene una factorización PLU con pivoteo parcial | `demostrado` | Demostración constructiva, que es simultáneamente el algoritmo. |
| La forma escalonada reducida es única | `demostrado` | Se demuestra porque la unicidad es lo que permite leer el rango desde la forma. |
| Las resoluciones triangulares son regresivamente estables | `citado` | Citado a Higham; el análisis completo excede el nivel donde aparece primero y el atlas lo dice. |

[[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]]

## Rango, Núcleo y los Cuatro Subespacios

| Enunciado | Estado | Nota |
|---|---|---|
| Teorema rango-nulidad | `demostrado` | Demostrado extendiendo una base del núcleo a una base del dominio. |
| El rango fila es igual al rango columna | `demostrado` | Demostrado directamente; el resultado no es obvio y el atlas no finge que lo sea. |
| El espacio fila es el complemento ortogonal del núcleo | `demostrado` | Demostrado una vez disponibles los productos internos, y usado para caracterizar la solución de norma mínima. |
| El espacio columna es el complemento ortogonal del núcleo izquierdo | `demostrado` | El mismo argumento aplicado a la transpuesta. |
| Ax = b es resoluble exactamente cuando b está en el espacio columna | `demostrado` | Una reformulación que convierte la resolubilidad en una pregunta de pertenencia a un subespacio. |

[[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]]

## Determinantes, Volumen y Orientación

| Enunciado | Estado | Nota |
|---|---|---|
| Hay exactamente una función multilineal alternada normalizada sobre las columnas | `demostrado` | La demostración de unicidad es lo que convierte la definición geométrica en un objeto computable. |
| det(AB) es igual a det(A) por det(B) | `demostrado` | Demostrado desde la caracterización axiomática, lo que acorta el argumento. |
| det(A transpuesta) es igual a det(A) | `demostrado` | Demostrado vía la factorización LU, lo que además explica por qué no es obvio desde el dibujo de volumen. |
| A es invertible si y solo si su determinante es no nulo | `demostrado` | Demostrado en ambas direcciones e inmediatamente matizado: no nulo no es lo mismo que numéricamente seguro. |

[[linear-algebra/determinants-volume-and-orientation/index|Determinantes, Volumen y Orientación]]

## Productos Internos, Normas y Ortogonalidad

| Enunciado | Estado | Nota |
|---|---|---|
| Desigualdad de Cauchy-Schwarz | `demostrado` | Demostrada con el argumento cuadrático estándar, con el caso de igualdad caracterizado. |
| Desigualdad triangular | `demostrado` | Derivada de Cauchy-Schwarz. |
| Pitágoras para vectores ortogonales | `demostrado` | Una demostración de tres líneas que hace inmediata la geometría de la proyección. |
| Las matrices ortogonales preservan la norma 2 | `demostrado` | Demostrado desde la propiedad de adjunta de la transpuesta. |
| Todo espacio con producto interno de dimensión finita tiene una base ortonormal | `demostrado` | Demostrado constructivamente por Gram-Schmidt, que es por qué la demostración también es el algoritmo. |

[[linear-algebra/inner-products-norms-and-orthogonality/index|Productos Internos, Normas y Ortogonalidad]]

## Proyecciones, Mínimos Cuadrados y QR

| Enunciado | Estado | Nota |
|---|---|---|
| La proyección ortogonal sobre un subespacio existe y es única | `demostrado` | Existencia por construcción desde una base ortonormal, unicidad por la caracterización de ortogonalidad. |
| La matriz de proyección satisface P al cuadrado igual a P y P igual a P transpuesta | `demostrado` | Ambas demostradas directamente desde la construcción. |
| La solución de mínimos cuadrados satisface las ecuaciones normales | `demostrado` | Derivada de la ortogonalidad del residuo al espacio columna. |
| Toda matriz tiene una factorización QR | `demostrado` | Demostración constructiva vía reflexiones de Householder. |
| Householder QR es regresivamente estable | `citado` | Citado a Higham y Trefethen; el análisis completo se difiere y la diferencia se declara. |

[[linear-algebra/projections-least-squares-and-qr/index|Proyecciones, Mínimos Cuadrados y QR]]

## Autovalores, Autovectores y Diagonalización

| Enunciado | Estado | Nota |
|---|---|---|
| Todo operador lineal sobre un espacio vectorial complejo no nulo de dimensión finita tiene un autovalor | `demostrado` | Demostrado con el argumento polinomial de Axler, que evita los determinantes por completo. |
| Autovectores de autovalores distintos son linealmente independientes | `demostrado` | Demostrado por inducción; es la razón por la que autovalores distintos garantizan diagonalizabilidad. |
| La multiplicidad geométrica es a lo sumo la algebraica | `demostrado` | Demostrado directamente, y el caso estricto exhibido con una matriz defectiva. |
| Matrices similares tienen los mismos autovalores | `demostrado` | Inmediato desde la definición de similaridad, y la razón por la que los autovalores describen la transformación. |
| La traza es la suma de los autovalores y el determinante es su producto | `demostrado` | Ambos demostrados desde el polinomio característico, con la multiplicidad contada correctamente. |
| Convergencia del algoritmo QR sin shifts | `diferido` | Genuinamente por encima del nivel donde aparece el algoritmo. Citado a Trefethen y Bau, y explícitamente no demostrado acá. |

[[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]]

## Matrices Simétricas, Teorema Espectral y Formas Cuadráticas

| Enunciado | Estado | Nota |
|---|---|---|
| Una matriz simétrica real tiene solo autovalores reales | `demostrado` | Demostración corta vía el producto interno complejo, incluida completa. |
| Teorema espectral para matrices simétricas reales | `demostrado` | Toda matriz simétrica real es ortogonalmente diagonalizable. Demostrado, con cada hipótesis ejercitada. |
| Autovectores de una matriz simétrica para autovalores distintos son ortogonales | `demostrado` | Una demostración de tres líneas que carga la mayor parte de la intuición del teorema. |
| Una matriz simétrica es definida positiva si y solo si todos sus autovalores son positivos | `demostrado` | Demostrado en ambas direcciones vía la descomposición espectral. |
| La factorización de Cholesky existe si y solo si la matriz es definida positiva | `demostrado` | Demostración constructiva; el algoritmo y el teorema son el mismo objeto. |
| Criterio de Sylvester | `citado` | Citado a Horn y Johnson; la demostración es más larga que su valor pedagógico en este punto y el atlas lo dice. |

[[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Matrices Simétricas, Teorema Espectral y Formas Cuadráticas]]

## Descomposición en Valores Singulares y Estructura de Rango Bajo

| Enunciado | Estado | Nota |
|---|---|---|
| Toda matriz real tiene una descomposición en valores singulares | `demostrado` | Demostrado vía el teorema espectral aplicado a A transpuesta A, con el caso deficiente de rango tratado explícitamente. |
| Los valores singulares son las raíces de los autovalores de A transpuesta A | `demostrado` | Demostrado directamente, e inmediatamente señalado como mala forma de calcularlos. |
| Teorema de Eckart-Young-Mirsky | `demostrado` | Demostrado para la norma espectral; el caso de Frobenius se enuncia y se cita. |
| La pseudoinversa da la solución de mínimos cuadrados de norma mínima | `demostrado` | Demostrado desde la SVD, lo que vuelve transparente el argumento. |
| El número de condición en norma 2 es el cociente entre el mayor y el menor valor singular | `demostrado` | Demostrado desde la definición de la norma 2 inducida. |

[[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]]

## Geometría en Dimensión Alta y el Fracaso de la Intuición

| Enunciado | Estado | Nota |
|---|---|---|
| Lema de Johnson-Lindenstrauss | `citado` | Enunciado exactamente, con la dimensión objetivo y la probabilidad de fallo explícitas. La demostración completa necesita desigualdades de concentración de Mathematics Atlas III y se difiere dando esa razón. |
| La norma cuadrada esperada de un vector gaussiano aleatorio crece linealmente con la dimensión | `demostrado` | Un cálculo corto, incluido porque es la semilla de toda afirmación de concentración de acá. |
| La proyección aleatoria preserva productos internos en esperanza | `demostrado` | Demostrado directamente; el enunciado sobre la varianza se cita. |
| La fracción del volumen de una bola dentro de una cáscara de ancho relativo épsilon tiende a uno | `demostrado` | Un cálculo de una línea con una consecuencia notablemente antiintuitiva. |

[[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|Geometría en Dimensión Alta y el Fracaso de la Intuición]]

## Embeddings, Similaridad y Geometría Semántica

| Enunciado | Estado | Nota |
|---|---|---|
| Sobre vectores unitarios, similaridad coseno y distancia euclídea inducen el mismo ranking | `demostrado` | Una demostración de dos líneas, y la razón por la que normalizar es una decisión de modelado y no un paso de formato. |
| La mejor aproximación de rango k de una matriz de embeddings es su SVD truncada | `demostrado` | Eckart-Young aplicado acá; la consecuencia sobre la calidad del retrieval se mide, no se deriva. |
| La proyección aleatoria preserva distancias de a pares dentro de una distorsión declarada | `citado` | Johnson-Lindenstrauss traído de la rama anterior con la misma diferencia. |

[[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similaridad y Geometría Semántica]]

## Álgebra Lineal Numérica, Estabilidad y Verificación

| Enunciado | Estado | Nota |
|---|---|---|
| El número de condición acota el error relativo hacia adelante en términos del error relativo regresivo | `demostrado` | Demostrado para el caso de sistemas lineales; esta desigualdad es la razón por la que el condicionamiento es el número que importa. |
| La sustitución triangular es regresivamente estable | `citado` | Citado a Higham, capítulo 8. El análisis completo es largo y el atlas no finge haberlo dado. |
| Householder QR es regresivamente estable | `citado` | Citado a Higham, capítulo 19, con la constante explicitada. |
| Gram-Schmidt clásico pierde ortogonalidad proporcionalmente al cuadrado del número de condición | `citado` | Citado, y medido independientemente en Spectra v6 para que se vean juntas la cota y la medición. |

[[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]]

**Conecta con:** [[linear-algebra/invariant-registry|Registro de invariantes]] · [[linear-algebra/notation-registry|Registro de notación]] · [[linear-algebra/spectra-roadmap|Spectra]]
