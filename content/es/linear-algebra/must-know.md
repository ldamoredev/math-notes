---
title: Lo que hay que saber
description: Las diez ideas sin las cuales nada del resto de este atlas se sostiene.
tags: [linear-algebra, orientation]
order: 2
updated: 2026-07-24
featured: false
draft: false
---

# Lo que hay que saber

Diez ideas. Si falta cualquiera, nada de lo construido encima se sostiene. Esta página es un mapa corto y honesto, no un resumen del atlas.

## 1. Un vector es un elemento de un espacio, no una lista de números

Los ocho axiomas dicen qué deben satisfacer la suma y la multiplicación por escalar. Todo lo que los satisfaga es un espacio vectorial, y todo teorema de este atlas le aplica: $\mathbb{R}^n$, polinomios, funciones reales, matrices, sucesiones infinitas. La lista de números aparece recién después de elegir una base, y cambia cuando cambia la base mientras el vector no.

## 2. Una base es una elección, y la dimensión es un teorema

Una base es un conjunto que genera el espacio sin nada redundante. Que toda base del mismo espacio tenga el mismo tamaño es un teorema, no una observación, y es lo que hace que la dimensión esté bien definida. La base canónica es cómoda, no privilegiada.

## 3. Las coordenadas son una descripción, no el objeto

Fijá una base $B$ y un vector $v$ adquiere una lista de coordenadas $[v]_B$. Fijá otra base y adquiere otra distinta. Confundir la descripción con el objeto es la raíz de casi toda la confusión del área, y es por eso que el cambio de base es la idea más subestimada de acá.

## 4. Una matriz es una transformación lineal escrita en una base elegida

La linealidad es una restricción severa: fuerza a que la transformación quede completamente determinada por lo que le hace a una base. Escribí esas imágenes como columnas y tenés la matriz $[T]_B$. Sin base declarada, la grilla de números no significa nada.

## 5. El producto de matrices es composición

Aplicá una transformación, después otra. Preguntá qué matriz representa el resultado. La fórmula fila por columna cae de esa pregunta, que también es por qué el producto es asociativo, por qué no conmuta, y por qué el orden de asociación cambia la cuenta de operaciones y no la respuesta.

## 6. El determinante es volumen orientado

Pasá el cubo unitario por la transformación y medí lo que sale, signo incluido. Eso es el determinante. La multiplicatividad se vuelve obvia, un determinante nulo se vuelve el colapso de una dimensión, y la expansión de cofactores se vuelve consecuencia y no definición. No es una medida de qué tan invertible es una matriz; eso es el número de condición.

## 7. El rango es cuántas direcciones sobreviven realmente

Una transformación parte su dominio en lo que sobrevive y lo que se aniquila, y su codominio en lo alcanzable y lo no alcanzable. El rango cuenta las direcciones que sobreviven, $\operatorname{rank} + \operatorname{nullity} = n$ siempre, y los cuatro subespacios son la descripción estructural completa de la transformación.

## 8. Un producto interno es lo que te da geometría

Longitud, ángulo, ortogonalidad y proyección no existen en un espacio vectorial pelado. Un producto interno los agrega. Cauchy-Schwarz es lo que hace legal al coseno, y la similaridad coseno en un sistema de retrieval es ese producto interno sobre vectores normalizados y nada más.

## 9. Los autovectores son las direcciones que una transformación deja quietas, y la SVD generaliza eso a toda matriz

Sobre un autovector la transformación es solo multiplicación por un número. Las matrices simétricas siempre tienen una base ortonormal de autovectores —ese es el teorema espectral, y las matrices de covarianza, de Gram, hessianos y laplacianos son todas simétricas. La descomposición en valores singulares extiende la idea a toda matriz, cuadrada o no, invertible o no:

<!-- math-alt: A es igual a U por Sigma por V transpuesta, una rotación, después un escalado alineado con los ejes, después otra rotación -->
$$A = U \Sigma V^{\top}$$

que es una rotación, un escalado alineado con los ejes, y otra rotación. Rango numérico, pseudoinversa, número de condición, aproximación óptima de rango bajo y PCA salen todos de esa única factorización.

## 10. El punto flotante no son los números reales, y la brecha es medible

Las identidades exactas se vuelven aproximaciones. $Q^{\top}Q = I$ se vuelve $\lVert Q^{\top}Q - I \rVert \le \text{tol}$, y el tamaño de esa tolerancia depende del algoritmo y del número de condición $\kappa(A) = \sigma_{\max}/\sigma_{\min}$. Un residuo chico demuestra estabilidad regresiva, no exactitud. La doble precisión da alrededor de dieciséis dígitos, y un número de condición de $10^{12}$ deja cuatro.

Nunca compares floats por igualdad. Toda afirmación numérica declara norma, tolerancia y justificación.

**Conecta con:** [[linear-algebra/start-here|Empezá por acá]] · [[linear-algebra/misconception-registry|Registro de misconceptions]] · [[linear-algebra/notation-registry|Registro de notación]]
