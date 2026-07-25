---
title: Registro de invariantes
description: Toda afirmación que el atlas espera que valga, escrita para poder ejecutarse como property test en vez de creerse.
tags: [linear-algebra, registry, invariants]
order: 5
updated: 2026-07-24
featured: false
draft: false
---

# Registro de invariantes

Un invariante acá es una afirmación que Spectra puede verificar. Los invariantes exactos valen sobre la implementación racional sin matices. Los numéricos valen dentro de una tolerancia declarada, y un invariante numérico sin norma y sin tolerancia no es un invariante: es una esperanza.

La regla que gobierna este registro: **una tolerancia nunca se ensancha para que pase un test que falla.** Un invariante que falla se investiga. Si la tolerancia estaba mal, la derivación que la produjo estaba mal, y lo que se corrige es la derivación.

| ID | Invariante | Rama | Spectra |
|---|---|---|---|
| LA-001 | Todo símbolo usado en una nota está declarado en esa nota o ya presente en el registro de notación. | Lenguaje Matemático, Notación y Demostración | v16 |
| LA-002 | Todo enunciado de teorema en el atlas tiene exactamente uno de tres estados: demostrado, citado o diferido. | Lenguaje Matemático, Notación y Demostración | v16 |
| LA-003 | Un argumento visual nunca se etiqueta como demostración. | Lenguaje Matemático, Notación y Demostración | v16 |
| LA-004 | Las leyes de campo valen exactamente sobre la implementación racional y se verifican con property tests. | Conjuntos, Funciones, Relaciones y Estructura | v0 |
| LA-005 | La aritmética de punto flotante satisface las leyes de campo solo aproximadamente, y el atlas registra qué ley falla primero y por cuánto. | Conjuntos, Funciones, Relaciones y Estructura | v0 |
| LA-006 | La composición de funciones es asociativa, y la implementación se testea para eso en vez de asumirlo. | Conjuntos, Funciones, Relaciones y Estructura | v0 |
| LA-007 | Asociatividad, conmutatividad, identidad e inverso valen exactamente sobre la implementación racional. | Vectores, Espacios Vectoriales y Axiomas | v0 |
| LA-008 | La distributividad vale exactamente sobre la implementación racional. | Vectores, Espacios Vectoriales y Axiomas | v0 |
| LA-009 | La suma en punto flotante viola la asociatividad, y el atlas exhibe una terna concreta donde eso ocurre. | Vectores, Espacios Vectoriales y Axiomas | v0 |
| LA-010 | Una incompatibilidad de dimensiones es un error de tipo o un error explícito en runtime, nunca un broadcast silencioso. | Vectores, Espacios Vectoriales y Axiomas | v0 |
| LA-011 | Las coordenadas hacen round-trip exacto sobre la implementación racional: coordenadas y después reconstrucción devuelve el vector original. | Span, Independencia, Base y Dimensión | v1 |
| LA-012 | Una base de un espacio de dimensión n tiene exactamente n elementos. | Span, Independencia, Base y Dimensión | v1 |
| LA-013 | Cualesquiera n+1 vectores en un espacio de dimensión n se reportan como dependientes. | Span, Independencia, Base y Dimensión | v1 |
| LA-014 | Una matriz de cambio de base es invertible, y su inversa es el cambio de base en la otra dirección. | Span, Independencia, Base y Dimensión | v1 |
| LA-015 | Convertir un vector a coordenadas y volver devuelve el original exactamente sobre los racionales. | Coordenadas, Cambio de Base y Similaridad | v1 |
| LA-016 | La matriz de cambio de base de B a C es la inversa de la de C a B. | Coordenadas, Cambio de Base y Similaridad | v1 |
| LA-017 | La misma transformación representada en dos bases produce matrices similares, verificado numéricamente dentro de una tolerancia declarada. | Coordenadas, Cambio de Base y Similaridad | v1 |
| LA-018 | Toda matriz sin base declarada es rechazada por la capa de representación. | Coordenadas, Cambio de Base y Similaridad | v1 |
| LA-019 | T(ax + by) es igual a aT(x) + bT(y) para escalares y vectores generados aleatoriamente, exactamente sobre racionales y dentro de tolerancia sobre floats. | Transformaciones Lineales y sus Matrices | v2 |
| LA-020 | La matriz construida desde la acción sobre una base reproduce la transformación en todo vector de prueba. | Transformaciones Lineales y sus Matrices | v2 |
| LA-021 | Una transformación se rechaza como no lineal cuando el property test encuentra un contraejemplo, y el contraejemplo se reporta. | Transformaciones Lineales y sus Matrices | v2 |
| LA-022 | matrix(T compuesta con S) es igual a matrix(T) por matrix(S), exactamente sobre racionales. | Álgebra de Matrices, Composición e Inversas | v2 |
| LA-023 | El producto de matrices es asociativo dentro de una tolerancia declarada sobre floats, y la deriva se reporta. | Álgebra de Matrices, Composición e Inversas | v2 |
| LA-024 | A por su inversa da la identidad dentro de una tolerancia justificada por el número de condición, nunca por igualdad exacta. | Álgebra de Matrices, Composición e Inversas | v2 |
| LA-025 | La misma transformación en dos bases da matrices similares. | Álgebra de Matrices, Composición e Inversas | v2 |
| LA-026 | PA es igual a LU dentro de una tolerancia declarada, con la norma explicitada. | Sistemas Lineales, Eliminación y Factorización | v3, v15 |
| LA-027 | El residuo de una solución calculada se reporta y nunca se asume cero. | Sistemas Lineales, Eliminación y Factorización | v3, v15 |
| LA-028 | Los multiplicadores producidos por el pivoteo parcial están acotados por uno en valor absoluto. | Sistemas Lineales, Eliminación y Factorización | v3, v15 |
| LA-029 | Un sistema inconsistente se reporta como inconsistente en vez de devolverse como respuesta de mínimos cuadrados sin decirlo. | Sistemas Lineales, Eliminación y Factorización | v3, v15 |
| LA-030 | rango más nulidad es igual a la cantidad de columnas. | Rango, Núcleo y los Cuatro Subespacios | v4 |
| LA-031 | Todo vector de la base del núcleo satisface Ax = 0 dentro de una tolerancia declarada. | Rango, Núcleo y los Cuatro Subespacios | v4 |
| LA-032 | Los vectores del espacio fila son ortogonales a los del núcleo dentro de una tolerancia declarada. | Rango, Núcleo y los Cuatro Subespacios | v4 |
| LA-033 | El rango numérico se reporta junto con la tolerancia que lo produjo, y cambiar la tolerancia cambia el rango reportado. | Rango, Núcleo y los Cuatro Subespacios | v4 |
| LA-034 | det(AB) es igual a det(A) por det(B) dentro de una tolerancia declarada. | Determinantes, Volumen y Orientación | v5 |
| LA-035 | det(A transpuesta) es igual a det(A) dentro de una tolerancia declarada. | Determinantes, Volumen y Orientación | v5 |
| LA-036 | Intercambiar dos filas cambia el signo exactamente. | Determinantes, Volumen y Orientación | v5 |
| LA-037 | det(A) es cero exactamente cuando A es singular en aritmética exacta, y el atlas nunca usa un determinante calculado como test de singularidad. | Determinantes, Volumen y Orientación | v5 |
| LA-038 | Cauchy-Schwarz vale para todos los pares generados, dentro de una tolerancia declarada sobre floats. | Productos Internos, Normas y Ortogonalidad | v6 |
| LA-039 | La desigualdad triangular vale para todos los pares generados, dentro de una tolerancia declarada. | Productos Internos, Normas y Ortogonalidad | v6 |
| LA-040 | Las matrices ortogonales preservan la norma 2 dentro de una tolerancia justificada por el épsilon de máquina. | Productos Internos, Normas y Ortogonalidad | v6 |
| LA-041 | El valor medido de la norma de Q transpuesta Q menos la identidad se mantiene por debajo de una tolerancia declarada y dependiente del algoritmo, y las dos variantes de Gram-Schmidt declaran tolerancias distintas. | Productos Internos, Normas y Ortogonalidad | v6 |
| LA-042 | P al cuadrado es igual a P dentro de una tolerancia declarada. | Proyecciones, Mínimos Cuadrados y QR | v7 |
| LA-043 | P es igual a P transpuesta dentro de una tolerancia declarada. | Proyecciones, Mínimos Cuadrados y QR | v7 |
| LA-044 | El residuo es ortogonal al espacio columna dentro de una tolerancia declarada. | Proyecciones, Mínimos Cuadrados y QR | v7 |
| LA-045 | Sobre una entrada mal condicionada, la ruta QR produce menor error hacia adelante que las ecuaciones normales, y el experimento reporta ambos. | Proyecciones, Mínimos Cuadrados y QR | v7 |
| LA-046 | La norma de Av menos lambda v se mantiene dentro de una tolerancia declarada para cada par calculado. | Autovalores, Autovectores y Diagonalización | v9 |
| LA-047 | La traza es igual a la suma de los autovalores calculados dentro de una tolerancia declarada. | Autovalores, Autovectores y Diagonalización | v9 |
| LA-048 | El determinante es igual al producto de los autovalores calculados dentro de una tolerancia declarada. | Autovalores, Autovectores y Diagonalización | v9 |
| LA-049 | Matrices similares producen los mismos autovalores dentro de una tolerancia declarada. | Autovalores, Autovectores y Diagonalización | v9 |
| LA-050 | Una matriz simétrica produce autovalores con parte imaginaria nula dentro de una tolerancia declarada. | Matrices Simétricas, Teorema Espectral y Formas Cuadráticas | v10 |
| LA-051 | La norma de A menos Q Lambda Q transpuesta se mantiene dentro de una tolerancia declarada. | Matrices Simétricas, Teorema Espectral y Formas Cuadráticas | v10 |
| LA-052 | La norma de Q transpuesta Q menos la identidad se mantiene dentro de una tolerancia declarada. | Matrices Simétricas, Teorema Espectral y Formas Cuadráticas | v10 |
| LA-053 | Cholesky tiene éxito exactamente sobre las entradas clasificadas como definidas positivas, y los casos de borde se reportan en vez de esconderse. | Matrices Simétricas, Teorema Espectral y Formas Cuadráticas | v10 |
| LA-054 | La norma de A menos U Sigma V transpuesta se mantiene dentro de una tolerancia declarada. | Descomposición en Valores Singulares y Estructura de Rango Bajo | v11, v12 |
| LA-055 | U y V son ortogonales dentro de una tolerancia declarada. | Descomposición en Valores Singulares y Estructura de Rango Bajo | v11, v12 |
| LA-056 | Los valores singulares son no negativos y se devuelven en orden no creciente. | Descomposición en Valores Singulares y Estructura de Rango Bajo | v11, v12 |
| LA-057 | El rango numérico es la cantidad de valores singulares por encima del umbral declarado, y el umbral es parte del resultado devuelto. | Descomposición en Valores Singulares y Estructura de Rango Bajo | v11, v12 |
| LA-058 | El número de condición en norma 2 es sigma max sobre sigma min dentro de una tolerancia declarada. | Descomposición en Valores Singulares y Estructura de Rango Bajo | v11, v12 |
| LA-059 | Toda afirmación de esta rama viene acompañada de un experimento con seed y su salida medida. | Geometría en Dimensión Alta y el Fracaso de la Intuición | v13 |
| LA-060 | Las mediciones reportadas incluyen seed, rango de dimensiones, tamaño de muestra y estimador usado. | Geometría en Dimensión Alta y el Fracaso de la Intuición | v13 |
| LA-061 | La distorsión medida bajo proyección aleatoria se mantiene dentro de la cota de Johnson-Lindenstrauss para la probabilidad de fallo declarada. | Geometría en Dimensión Alta y el Fracaso de la Intuición | v13 |
| LA-062 | El recall en k siempre se mide contra la búsqueda exacta por fuerza bruta sobre los mismos datos y la misma seed. | Embeddings, Similaridad y Geometría Semántica | v14 |
| LA-063 | Los vectores normalizados tienen norma unitaria dentro de una tolerancia declarada, y la tolerancia se explicita. | Embeddings, Similaridad y Geometría Semántica | v14 |
| LA-064 | El ranking por coseno y el euclídeo coinciden sobre vectores normalizados, verificado como property test. | Embeddings, Similaridad y Geometría Semántica | v14 |
| LA-065 | Todo speedup reportado viene acompañado del recall que costó. | Embeddings, Similaridad y Geometría Semántica | v14 |
| LA-066 | Ningún test compara valores de punto flotante por igualdad exacta. | Álgebra Lineal Numérica, Estabilidad y Verificación | v8, v15, v16 |
| LA-067 | Toda comparación numérica declara tolerancia, norma usada y justificación en términos de épsilon de máquina y número de condición. | Álgebra Lineal Numérica, Estabilidad y Verificación | v8, v15, v16 |
| LA-068 | Todo error reportado viene acompañado del número de condición de la entrada que lo produjo. | Álgebra Lineal Numérica, Estabilidad y Verificación | v8, v15, v16 |
| LA-069 | Todo experimento es reproducible desde una seed declarada. | Álgebra Lineal Numérica, Estabilidad y Verificación | v8, v15, v16 |
| LA-070 | Una tolerancia nunca se ensancha para que pase un test que falla; un invariante que falla se investiga. | Álgebra Lineal Numérica, Estabilidad y Verificación | v8, v15, v16 |

## Modos de fallo numérico por rama

- **Lenguaje Matemático, Notación y Demostración** — Ninguno todavía: esta rama es previa a lo numérico. Su aporte al trabajo numérico es el hábito de declarar hipótesis, que es exactamente lo que es declarar una tolerancia.
- **Conjuntos, Funciones, Relaciones y Estructura** — El punto flotante no es un campo. La suma no es asociativa, la multiplicación no distribuye exactamente sobre la suma, y no hay inverso multiplicativo exacto para la mayoría de los elementos. Esta rama es donde ese hecho se mide por primera vez en vez de solo enunciarse.
- **Vectores, Espacios Vectoriales y Axiomas** — La suma en punto flotante no es asociativa, así que `(a+b)+c` y `a+(b+c)` pueden diferir. La cancelación entre magnitudes casi iguales destruye dígitos significativos. Ambas se demuestran en v0 con valores concretos en vez de describirse en abstracto.
- **Span, Independencia, Base y Dimensión** — Testear independencia en punto flotante es una decisión de rango disfrazada. Vectores casi dependientes se reportan independientes si el umbral de pivote es muy chico y dependientes si es muy grande, y ninguna respuesta está equivocada sin una tolerancia declarada.
- **Coordenadas, Cambio de Base y Similaridad** — Componer muchos cambios de base multiplica el condicionamiento. Una base mal condicionada amplifica el error en cada round-trip, y el atlas mide la deriva sobre conversiones repetidas en vez de asumirla nula.
- **Transformaciones Lineales y sus Matrices** — Verificar linealidad numéricamente es una decisión de tolerancia. Una transformación lineal en aritmética exacta falla un test de igualdad exacta en punto flotante, así que el property test declara norma y tolerancia y justifica ambas.
- **Álgebra de Matrices, Composición e Inversas** — El producto de matrices en punto flotante no es asociativo, y la discrepancia crece con el número de condición y con la dimensión. Invertir una matriz y multiplicar es medibleme nte peor que resolver, y Spectra mide ambas cosas.
- **Sistemas Lineales, Eliminación y Factorización** — Los pivotes chicos amplifican el error catastróficamente. La matriz de Hilbert produce una solución calculada completamente equivocada mientras su residuo parece chico, que es la demostración canónica de que un residuo chico no es evidencia de una respuesta correcta.
- **Rango, Núcleo y los Cuatro Subespacios** — Un rango calculado con tests de cero exacto sobre pivotes en punto flotante no significa nada. Una matriz casi deficiente de rango reporta rango completo, y la solución resultante queda dominada por ruido. El rango determinado por valores singulares con umbral declarado es la versión honesta.
- **Determinantes, Volumen y Orientación** — Los determinantes hacen overflow y underflow mucho antes de que la matriz sea numéricamente interesante: para una matriz bien condicionada de tamaño cien con entradas cercanas a diez, el determinante se sale del rango de double. Escalar A por un décimo divide el determinante por diez a la n y deja el número de condición igual.
- **Productos Internos, Normas y Ortogonalidad** — Gram-Schmidt clásico pierde ortogonalidad proporcionalmente al cuadrado del número de condición; el modificado la pierde proporcionalmente al número de condición. Ambas se miden sobre la misma entrada en Spectra v6 en vez de compararse por reputación.
- **Proyecciones, Mínimos Cuadrados y QR** — Formar A transpuesta A eleva al cuadrado el número de condición, lo que reduce a la mitad la cantidad de dígitos correctos. Sobre una matriz con número de condición de diez a la octava, las ecuaciones normales devuelven una solución sin ningún dígito correcto mientras QR todavía devuelve alrededor de ocho.
- **Autovalores, Autovectores y Diagonalización** — Los autovalores de matrices no simétricas pueden ser extremadamente sensibles a perturbaciones: un cambio en el último bit de una entrada puede mover un autovalor una cantidad gobernada por el condicionamiento del autovector. Las matrices casi defectivas son el peor caso, y Spectra exhibe una.
- **Matrices Simétricas, Teorema Espectral y Formas Cuadráticas** — La definitud es una condición de borde y el punto flotante se lleva mal con los bordes. Una matriz definida positiva por un margen menor al error de redondeo puede fallar Cholesky, y una matriz semidefinida puede parecer indefinida por un autovalor negativo diminuto. Ambas se demuestran con ejemplos con seed.
- **Descomposición en Valores Singulares y Estructura de Rango Bajo** — Formar A transpuesta A explícitamente eleva al cuadrado el número de condición y destruye los valores singulares chicos: para una matriz con número de condición de diez a la octava, los valores singulares más chicos calculados así no tienen ningún dígito correcto. El atlas implementa la ruta ingenua, mide el daño, y después nombra el enfoque de bidiagonalización que usan las librerías de producción.
- **Geometría en Dimensión Alta y el Fracaso de la Intuición** — Los cálculos de distancia en dimensión alta acumulan error sobre la suma de cuadrados, y la cancelación importa al comparar distancias casi iguales. Como las distancias se concentran, las comparaciones que importan son exactamente las de cantidades casi iguales, que es el peor caso para el punto flotante.
- **Embeddings, Similaridad y Geometría Semántica** — La similaridad coseno entre vectores casi idénticos es una diferencia de cantidades casi iguales y pierde precisión exactamente donde el ranking es más ajustado. Normalizar un vector cuya norma está cerca del umbral de underflow produce basura. Ambos casos reciben manejo explícito y test explícito.
- **Álgebra Lineal Numérica, Estabilidad y Verificación** — Esta rama es el catálogo: cancelación, overflow y underflow, pérdida de ortogonalidad, condicionamiento al cuadrado por ecuaciones normales y por formar A transpuesta A, detección errónea de rango por umbral no declarado, sensibilidad de autovalores cerca de la defectividad, y definitud decidida del lado equivocado del borde de redondeo.

**Conecta con:** [[linear-algebra/theorem-registry|Registro de teoremas]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]] · [[linear-algebra/spectra-roadmap|Spectra]]
