---
title: Empezá por acá
description: Cómo leer este atlas sin recordar nada de matemática y con expertise total en programación.
tags: [linear-algebra, orientation]
order: 1
updated: 2026-07-24
featured: false
draft: false
---

# Empezá por acá

## Qué es este atlas

Una reconstrucción del álgebra lineal desde los axiomas, escrita para alguien que es programador experto y no recuerda nada de matemática. Las dos mitades de esa frase sostienen todo.

**Cero matemática asumida.** No «seguro te acordás de las derivadas». No «ya viste matrices». Cada símbolo se declara donde aparece por primera vez, cada definición llega con el problema que la forzó, y cada teorema llega con demostración o con la declaración explícita de que se difiere y hacia qué fuente.

**Cero programación explicada.** Nunca se te va a explicar qué es un tipo, qué es la recursión, qué es un property test o por qué importa la inmutabilidad. Ese conocimiento se asume por completo y se usa constantemente.

## Prerrequisitos honestos

Aritmética y disposición. Esa es toda la lista.

No hace falta cálculo. No hace falta acordarse de lo que hiciste en una materia de la facultad hace diez años. Si podés leer `para todo x en S, P(x)` después de que te muestren una vez qué significa, podés leer este atlas. Si todavía no, [[linear-algebra/mathematical-language-notation-and-proof/index|la primera rama]] enseña exactamente eso antes de que pase cualquier otra cosa.

## Qué disparó esto

Construir un sistema de retrieval y entender embeddings a fondo. Ver que los conceptos relacionados caen cerca entre sí en un espacio vectorial, y darme cuenta de que la geometría debajo era una caja negra. Un ingeniero que lleva sistemas de AI de demo a producción no se puede permitir una caja negra ahí.

Este atlas existe para eliminarla. El punto final es [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|un motor de retrieval semántico]] reconstruido desde los axiomas de espacio vectorial sin importar una sola librería.

## Las dos correcciones que más importan

**Un vector no es una lista de números.** La lista es lo que obtenés después de elegir una base. Cambiá la base y la lista cambia mientras el vector no. Los polinomios, las funciones y las matrices también son vectores, y todo teorema de acá les aplica.

**Una matriz no es una tabla de números.** Es la representación de una transformación lineal en una base elegida. Las columnas son las imágenes de los vectores base. Sin base declarada, $[T]_B$ no significa nada, y Spectra rechaza cualquier matriz que llegue sin una.

## Cómo está construido el atlas

Ocho fases, dieciocho ramas. El orden es de dependencias, no de dificultad:

```text
lenguaje matemático y demostración
    ↓
espacios vectoriales y axiomas
    ↓
base, coordenadas y cambio de base
    ↓
transformaciones lineales como matrices
    ↓
eliminación y resolución
    ↓
rango, subespacios y estructura
    ↓
determinante como volumen
    ↓
productos internos y ortogonalidad
    ↓
proyección y mínimos cuadrados
    ↓
geometría en dimensión alta
    ↓
autovalores y teorema espectral
    ↓
descomposición en valores singulares
    ↓
aproximación de rango bajo y embeddings
    ↓
realidad numérica y verificación
```

Una rama, [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|álgebra lineal numérica, estabilidad y verificación]], está siempre activa. Aplica a todas las demás desde el primer hito.

## Cómo leer una página

Todo índice de rama declara lo mismo: qué introduce, por qué importa, el modelo mental, las preguntas que responde, qué está en alcance, qué queda deliberadamente fuera, de qué depende, sus notas candidatas, el hito de Spectra que alimenta, sus teoremas clave con estado de demostración, sus invariantes, sus modos de fallo numérico, las misconceptions que desarma y sus fuentes primarias.

Los tipos de nota están diferenciados y cada uno tiene forma fija: concepto, definición, teorema, técnica de demostración, intuición geométrica, computación, laboratorio numérico, misconception, puente y aplicación.

## Cómo leer una definición

Despacio, y como contrato. Preguntate: ¿qué se está nombrando? ¿Qué se cuantifica, y en qué orden? ¿Qué queda fijo y qué queda libre? ¿Qué se rompería si se quitara una condición? La primera nota de la primera rama es exactamente eso, trabajado.

## Cómo leer una demostración

Una demostración no es ceremonia. Es la explicación, comprimida. Leela una vez por la forma del argumento, una vez por el paso que no creíste, y una vez para ver qué hipótesis usó realmente cada paso. Si podés decir qué hipótesis rompería el argumento al quitarla, la leíste.

## Qué es Spectra y cómo usarlo

[[linear-algebra/spectra-roadmap|Spectra]] es un motor de álgebra lineal construido desde cero en TypeScript a lo largo de diecisiete hitos, desde los ocho axiomas hasta un motor de retrieval funcional. No tiene dependencias de álgebra lineal. NumPy y LAPACK aparecen solo como oráculos de verificación diferencial, siempre declarados como tales.

El método es: **demostralo, construilo, rompelo.** Demostrá el teorema. Implementalo desde las definiciones. Después encontrá la entrada donde el punto flotante rompe la identidad, y explicá por qué.

## Cómo leer una tolerancia

En álgebra exacta, $Q^{\top}Q = I$ es una identidad. En punto flotante, $\lVert Q^{\top}Q - I \rVert$ es un número chico no nulo cuyo tamaño depende del algoritmo y del condicionamiento de la entrada.

Este atlas nunca colapsa uno en el otro. Toda comparación numérica declara tres cosas: la tolerancia, la norma usada, y la justificación en términos del épsilon de máquina $\varepsilon$ y del número de condición. Una comparación sin las tres no se acepta, y una tolerancia nunca se ensancha para que pase un test que falla.

## Qué pertenece acá y qué no

**Acá:** álgebra lineal, geometría, teoría espectral, álgebra lineal numérica, lenguaje matemático y demostración.

**Acá no:** machine learning de ninguna clase. Sin training loops, sin backpropagation, sin arquitecturas de modelos, sin transformers. Los embeddings aparecen como aplicación culminante de la geometría, y el lado de modelos se enlaza al AI Atlas en vez de duplicarse.

**Deliberadamente diferido a atlas posteriores de esta serie:**

- `math-notes-ii` — análisis, cálculo y optimización. Límites, la derivada como mejor aproximación lineal, integración, gradientes, jacobianos, hessianos, optimización convexa.
- `math-notes-iii` — probabilidad, estadística e información. Espacios de probabilidad, variables aleatorias, concentración, inferencia, entropía.
- `math-notes-iv` — posiblemente matemática discreta, lógica y teoría de tipos.

Donde un tema pertenece a alguno de esos, este atlas lo dice en voz alta en vez de cubrirlo a medias.

## Seis maneras de entrar

- **Reconstrucción Absoluta** — demostración → conjuntos → espacios vectoriales → base → transformaciones lineales
- **Núcleo Geométrico** — transformaciones → subespacios → determinante → ortogonalidad → proyección
- **Ruta Espectral** — autovalores → diagonalización → teorema espectral → SVD → rango bajo
- **Embeddings y Retrieval** — productos internos → similaridad coseno → geometría en dimensión alta → SVD → búsqueda semántica
- **Ingeniería Numérica** — punto flotante → condicionamiento → estabilidad → tolerancia → verificación
- **Práctica de Demostración** — enunciados → estrategias → escribir demostraciones → property tests → Lean

Si estás reconstruyendo desde cero, tomá Reconstrucción Absoluta en orden y no saltees.

**Conecta con:** [[linear-algebra/must-know|Lo que hay que saber]] · [[linear-algebra/notation-registry|Registro de notación]] · [[linear-algebra/spectra-roadmap|Spectra]]
