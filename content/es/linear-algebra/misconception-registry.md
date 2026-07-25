---
title: Registro de misconceptions
description: Las creencias que este atlas existe para desarmar, reunidas en un solo lugar con la rama que hace el trabajo.
tags: [linear-algebra, registry, misconceptions]
order: 6
updated: 2026-07-24
featured: false
draft: false
---

# Registro de misconceptions

La mayor parte de lo que hace que el álgebra lineal se sienta arbitraria es un número chico de misconceptions que sostienen todo lo demás, instaladas en general por un curso que enseñó técnica sin significado. Este registro las nombra. Tres de ellas cargan el atlas entero:

1. **Un vector es una lista de números.** Es un elemento de un espacio; la lista es una representación en una base elegida.
2. **Una matriz es una tabla de números.** Es la representación de una transformación lineal en una base elegida, y sin base declarada no significa nada.
3. **Las identidades exactas sobreviven al punto flotante.** No lo hacen. Se vuelven mediciones con norma y tolerancia.

## Lenguaje Matemático, Notación y Demostración

- «Una demostración es una formalidad que podés saltear y aun así entender el resultado.» La demostración suele ser donde está la comprensión.
- «Si es obvio en el dibujo, está demostrado.» Un dibujo en dos dimensiones es evidencia sobre dos dimensiones y nada más.
- «Lema significa poco importante.» Un lema es un resultado enunciado para reusar; varios de los resultados más importantes de este atlas son lemas.

[[linear-algebra/mathematical-language-notation-and-proof/index|Lenguaje Matemático, Notación y Demostración]]

## Conjuntos, Funciones, Relaciones y Estructura

- «Una función es su fórmula.» Dos funciones con la misma fórmula y distinto codominio son funciones distintas, y la sobreyectividad depende del codominio.
- «`double` es un campo, más o menos.» No lo es, y el atlas mide la brecha en vez de saludarla de lejos.
- «Biyectiva significa invertible en el código.» Ser invertible como función matemática no dice nada sobre invertibilidad numérica.

[[linear-algebra/sets-functions-relations-and-structure/index|Conjuntos, Funciones, Relaciones y Estructura]]

## Vectores, Espacios Vectoriales y Axiomas

- «Un vector es una lista de números.» La lista es una representación en una base elegida; el vector es el elemento.
- «Un vector es una flecha con magnitud y dirección.» Cierto en el plano, inútil para un espacio de polinomios, y los axiomas cubren los dos.
- «Los axiomas son burocracia arbitraria.» Sacar cualquiera de ellos rompe un teorema específico, y el atlas muestra cuál.

[[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectores, Espacios Vectoriales y Axiomas]]

## Span, Independencia, Base y Dimensión

- «Independencia significa que ningún vector es múltiplo de otro.» Eso es independencia de a pares, que es estrictamente más débil.
- «La base canónica es la verdadera y las otras son transformaciones de ella.» Ninguna base está distinguida por los axiomas.
- «Testear independencia es exacto.» Es exacto sobre los racionales y una decisión de tolerancia sobre floats.

[[linear-algebra/span-independence-basis-and-dimension/index|Span, Independencia, Base y Dimensión]]

## Coordenadas, Cambio de Base y Similaridad

- «Las coordenadas son el vector.» Son una descripción relativa a una elección.
- «El cambio de base es multiplicar por alguna matriz.» Es una matriz específica determinada por dos bases, y equivocar su dirección es el error más común del área.
- «Las matrices similares son iguales después de simplificar.» Representan la misma transformación y en general no son iguales.

[[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordenadas, Cambio de Base y Similaridad]]

## Transformaciones Lineales y sus Matrices

- «Una matriz es un array bidimensional.» Un array es un layout de almacenamiento; una matriz es la representación de una transformación en una base.
- «Lineal significa que el gráfico es una recta.» `f(x) = x + 1` tiene gráfico recto y no es lineal.
- «Las columnas de una matriz son solo los datos.» Son las imágenes de los vectores base, y saberlo hace derivable el producto de matrices.

[[linear-algebra/linear-maps-and-their-matrices/index|Transformaciones Lineales y sus Matrices]]

## Álgebra de Matrices, Composición e Inversas

- «El producto de matrices es fila por columna porque esa es la definición.» Es así porque la composición lo fuerza.
- «A inversa por b es cómo se resuelve Ax = b.» Es cómo se obtiene una respuesta peor más lentamente.
- «La transpuesta simplemente da vuelta la matriz.» Da vuelta los índices, pero significa la adjunta, y ese significado es lo que sobrevive a un cambio de base.

[[linear-algebra/matrix-algebra-composition-and-inverses/index|Álgebra de Matrices, Composición e Inversas]]

## Sistemas Lineales, Eliminación y Factorización

- «Un residuo chico significa una solución exacta.» Significa estabilidad regresiva, y el error hacia adelante también depende del condicionamiento.
- «El pivoteo solo hace falta cuando un pivote es cero.» Un pivote apenas chico alcanza para perder la mayoría de los dígitos disponibles.
- «La eliminación es exacta porque las operaciones son simples.» Cada operación redondea, y los redondeos se acumulan.

[[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]]

## Rango, Núcleo y los Cuatro Subespacios

- «El rango es la cantidad de filas no nulas después de eliminar.» Eso es un procedimiento, y en punto flotante el procedimiento necesita un umbral.
- «Rango completo significa bien condicionada.» Una matriz puede tener rango completo y número de condición del orden de diez a la doce.
- «El núcleo es solo el vector cero para casi toda matriz.» Para cualquier matriz con más columnas que filas no lo es, y ese caso es el habitual en trabajo con datos.

[[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]]

## Determinantes, Volumen y Orientación

- «El determinante mide qué tan invertible es una matriz.» No lo hace. Lo hace el número de condición.
- «La expansión de cofactores es cómo se calculan los determinantes.» Es cómo se los define en muchos cursos y cómo casi nunca se los calcula.
- «Un determinante diminuto significa una matriz casi singular.» No, sin conocer la escala de las entradas.

[[linear-algebra/determinants-volume-and-orientation/index|Determinantes, Volumen y Orientación]]

## Productos Internos, Normas y Ortogonalidad

- «Similaridad coseno y distancia euclídea son métricas distintas con significados distintos.» Sobre vectores normalizados inducen el mismo ranking, y el atlas lo demuestra.
- «Normalizar es un detalle de preprocesamiento.» Cambia en qué geometría estás trabajando.
- «Gram-Schmidt es Gram-Schmidt.» Las variantes clásica y modificada producen ortogonalidad medibleme nte distinta sobre la misma entrada.

[[linear-algebra/inner-products-norms-and-orthogonality/index|Productos Internos, Normas y Ortogonalidad]]

## Proyecciones, Mínimos Cuadrados y QR

- «Proyección y normalización son la misma clase de operación.» La proyección cambia en qué subespacio estás; la normalización cambia solo la longitud.
- «Las ecuaciones normales son la definición de mínimos cuadrados.» Son una caracterización, y la peor para computar.
- «Los mínimos cuadrados necesitan estadística para tener sentido.» Necesitan un producto interno. La estadística es una capa aparte y posterior.

[[linear-algebra/projections-least-squares-and-qr/index|Proyecciones, Mínimos Cuadrados y QR]]

## Autovalores, Autovectores y Diagonalización

- «Autovalores y valores singulares son dos nombres para lo mismo.» Coinciden solo para matrices simétricas semidefinidas positivas, y el atlas los mantiene separados en todo el resto.
- «Toda matriz se puede diagonalizar.» Las matrices defectivas existen y no son exóticas.
- «Los autovalores complejos significan que algo salió mal.» Significan que la transformación rota, que es algo perfectamente común.

[[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]]

## Matrices Simétricas, Teorema Espectral y Formas Cuadráticas

- «Simétrica significa definida positiva.» La simetría da autovalores reales; la definitud además exige que sean positivos.
- «Un autovalor negativo diminuto significa que la matriz es indefinida.» Sobre una matriz semidefinida suele significar redondeo, y distinguir los casos requiere una tolerancia declarada.
- «El teorema espectral es un caso especial que casi nunca aplica.» Covarianza, Gram, hessiano y laplaciano son todas simétricas.

[[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Matrices Simétricas, Teorema Espectral y Formas Cuadráticas]]

## Descomposición en Valores Singulares y Estructura de Rango Bajo

- «La SVD es solo la descomposición espectral para matrices no cuadradas.» Aplica a toda matriz incluidas las cuadradas diagonalizables, donde en general difiere de la descomposición espectral.
- «Truncar a rango k pierde una cantidad impredecible.» Eckart-Young dice que el error en norma espectral es exactamente el siguiente valor singular.
- «PCA y SVD son técnicas distintas.» PCA es una SVD truncada de datos centrados, y el centrado es la única diferencia que importa.

[[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]]

## Geometría en Dimensión Alta y el Fracaso de la Intuición

- «La dimensión alta es como tres dimensiones con más lugar.» No lo es; el volumen se va a la superficie y las distancias convergen.
- «La maldición de la dimensionalidad significa que todo se vuelve más lento.» Es un enunciado sobre geometría, no sobre tiempo de ejecución, y las consecuencias de tiempo se siguen de la geometría.
- «Johnson-Lindenstrauss te deja comprimir a la dimensión que quieras.» La dimensión objetivo depende de la cantidad de puntos y de la distorsión que aceptes, y el lema no dice nada sobre preservar estructura más allá de las distancias de a pares.

[[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|Geometría en Dimensión Alta y el Fracaso de la Intuición]]

## Embeddings, Similaridad y Geometría Semántica

- «La geometría descubre significado.» El entrenamiento puso la estructura ahí; el álgebra lineal es el lenguaje donde puede expresarse y medirse.
- «La aritmética vectorial de conceptos funciona de forma confiable.» Funciona a veces, bajo condiciones, y el atlas declara las condiciones en vez de repetir el ejemplo famoso.
- «La similaridad coseno es una métrica distinta de la distancia euclídea.» Sobre vectores normalizados rankean idéntico, y la demostración son tres líneas.
- «Reducir dimensiones es gratis si el error es chico.» Un error de reconstrucción chico igual puede reordenar los primeros resultados, y solo una medición de recall lo resuelve.

[[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similaridad y Geometría Semántica]]

## Álgebra Lineal Numérica, Estabilidad y Verificación

- «La doble precisión alcanza, así que esto no me aplica.» Dieciséis dígitos y un número de condición de diez a la doce dejan cuatro.
- «Un residuo chico significa una respuesta exacta.» Significa estabilidad regresiva; el error hacia adelante además necesita el número de condición.
- «La librería es correcta, así que mi resultado es correcto.» Una librería regresivamente estable resuelve exactamente un problema cercano, y qué tan cercano es tu responsabilidad saberlo.
- «Las tolerancias son arbitrarias igual.» Una tolerancia derivada del épsilon de máquina y del condicionamiento no es arbitraria, y una tuneada hasta que el test pase no es una tolerancia.

[[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]]

**Conecta con:** [[linear-algebra/must-know|Lo que hay que saber]] · [[linear-algebra/theorem-registry|Registro de teoremas]]
