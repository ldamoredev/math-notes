---
title: Spectra Linear Algebra Engine — Roadmap
description: Un motor de álgebra lineal construido desde los axiomas hasta los embeddings, donde cada resultado se demuestra, se computa y se somete a estrés numérico.
tags: [linear-algebra, spectra, roadmap]
order: 7
updated: 2026-07-24
featured: false
draft: false
---

# Spectra Linear Algebra Engine — Roadmap

Spectra es el proyecto vertebrador de este atlas: un motor de álgebra lineal educativo escrito desde cero en TypeScript, sin ninguna dependencia de álgebra lineal, que crece a lo largo de diecisiete hitos desde los axiomas de espacio vectorial hasta un motor de retrieval semántico funcional. Ese arco es deliberado. Cierra exactamente la curiosidad que originó este atlas.

## La regla que obedece cada hito

Un hito no termina cuando el código corre. Termina cuando declara los objetos matemáticos que introduce, las definiciones formales, los teoremas involucrados, las demostraciones requeridas, la intuición geométrica, la implementación, los invariantes verificables como property tests, la complejidad computacional, el comportamiento numérico esperado, el modo de fallo numérico, el oráculo de verificación y la evidencia.

## Método: demostralo, construilo, rompelo

1. **Demostralo.** Enunciá el teorema, nombrá cada hipótesis y demostralo, o declará la demostración diferida y decí hacia qué fuente.
2. **Construilo.** Implementalo desde las definiciones, sin librería de álgebra lineal. La implementación es la evidencia de que la definición se entendió.
3. **Rompelo.** Encontrá la entrada donde la identidad exacta deja de valer en punto flotante, y explicá por qué falló ahí.

Todo hito de teorema debe llegar al paso tres.

## Arquitectura conceptual

```text
Scalars and Fields
   ↓
Vectors and Vector Spaces
   ↓
Bases and Coordinates
   ↓
Linear Maps
   ↓
Matrix Representations
   ├── Elimination and Factorization
   ├── Subspace Analysis
   ├── Inner Product Geometry
   └── Spectral Decomposition
   ↓
Numerical Kernel
   ├── Condition Estimation
   ├── Error Analysis
   └── Tolerance Policy
   ↓
Applications
   ├── Least Squares
   ├── PCA and Low-Rank
   └── Embedding and Retrieval Engine
   ↓
Verification Harness
```

Un monorepo modular, no un paquete por caja. Los procesos se separan solo por una razón pedagógica declarada.

## Hitos

### v0 — Escalares, vectores y los axiomas

- **Módulos:** Abstracción de campo sobre racionales exactos y floats, tipo vector genérico, los ocho axiomas como property tests, espacios no obvios.
- **Teoremas:** Unicidad del vector cero; unicidad del inverso aditivo; 0·v = 0.
- **Invariante:** Los ocho axiomas valen exactamente sobre ℚ; la suma en float ya viola la asociatividad.
- **Modo de fallo numérico:** Dimensiones incompatibles, coerción silenciosa entre campos y no-asociatividad del float confundida con un bug.
- **Artefacto:** Kernel Spectra v0 con una suite ejecutable de axiomas sobre dos campos.
- **Ramas:** [[linear-algebra/vectors-vector-spaces-and-axioms/index|Vectores, Espacios Vectoriales y Axiomas]] · [[linear-algebra/sets-functions-relations-and-structure/index|Conjuntos, Funciones, Relaciones y Estructura]]

### v1 — Span, independencia, base y coordenadas

- **Módulos:** Span, test de independencia, extracción de base, dimensión, vectores de coordenadas, matrices de cambio de base, round-trips.
- **Teoremas:** Lema de intercambio de Steinitz; toda base de un espacio de dimensión finita tiene el mismo cardinal.
- **Invariante:** Las coordenadas hacen round-trip exacto sobre ℚ; una base de un espacio de dimensión n tiene exactamente n elementos; el cambio de base es invertible.
- **Modo de fallo numérico:** Vectores casi dependientes declarados independientes porque nunca se declaró la tolerancia de pivote.
- **Artefacto:** Motor de bases Spectra v1 con backends exacto y de punto flotante.
- **Ramas:** [[linear-algebra/span-independence-basis-and-dimension/index|Span, Independencia, Base y Dimensión]] · [[linear-algebra/coordinates-change-of-basis-and-similarity/index|Coordenadas, Cambio de Base y Similaridad]]

### v2 — Transformaciones lineales y representación matricial

- **Módulos:** Transformaciones como funciones de primera clase, linealidad verificada por property testing, matriz derivada de la acción sobre una base, composición, similaridad.
- **Teoremas:** Una transformación lineal queda determinada por sus valores sobre una base; el producto de matrices es la composición.
- **Invariante:** T(ax + by) = aT(x) + bT(y); matrix(T ∘ S) = matrix(T) · matrix(S); una representación sin base declarada se rechaza.
- **Modo de fallo numérico:** Una matriz pasada entre dos módulos que asumían bases distintas.
- **Artefacto:** Capa de representación Spectra v2 donde cada matriz carga su base.
- **Ramas:** [[linear-algebra/linear-maps-and-their-matrices/index|Transformaciones Lineales y sus Matrices]] · [[linear-algebra/matrix-algebra-composition-and-inverses/index|Álgebra de Matrices, Composición e Inversas]]

### v3 — Eliminación, LU y resolución

- **Módulos:** Eliminación gaussiana, pivoteo parcial, LU y PLU, sustitución hacia adelante y hacia atrás, detección de singularidad, costo medido.
- **Teoremas:** Existencia de factorización LU con pivoteo parcial; cotas del factor de crecimiento.
- **Invariante:** PA = LU dentro de una tolerancia declarada; el residuo ‖Ax − b‖ se reporta, nunca se asume cero.
- **Modo de fallo numérico:** Un sistema mal condicionado cuya solución numérica es basura mientras el residuo sigue pareciendo chico.
- **Artefacto:** Solver Spectra v3 con un harness de comparación de pivoteo.
- **Ramas:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]]

### v4 — Rango, núcleo y los cuatro subespacios

- **Módulos:** Forma escalonada reducida, rango, base del núcleo, espacio columna, espacio fila, núcleo izquierdo, relaciones de ortogonalidad.
- **Teoremas:** Teorema rango-nulidad; teorema fundamental del álgebra lineal.
- **Invariante:** rango + nulidad = número de columnas; espacio fila ⟂ núcleo; espacio columna ⟂ núcleo izquierdo; el rango numérico declara su tolerancia.
- **Modo de fallo numérico:** Rango calculado con tests de cero exacto sobre pivotes en punto flotante.
- **Artefacto:** Analizador de subespacios Spectra v4 con rango parametrizado por tolerancia.
- **Ramas:** [[linear-algebra/rank-nullspace-and-the-four-subspaces/index|Rango, Núcleo y los Cuatro Subespacios]]

### v5 — El determinante como volumen

- **Módulos:** Determinante vía LU, interpretación de volumen orientado, multiplicatividad, efecto de operaciones elementales, cofactores como corolario.
- **Teoremas:** Unicidad de la forma multilineal alternada normalizada; multiplicatividad del determinante.
- **Invariante:** det(AB) = det(A)det(B); det(Aᵀ) = det(A); intercambiar filas cambia el signo; det(A) = 0 exactamente cuando A es singular.
- **Modo de fallo numérico:** Escalar una matriz por 0.1 para llevar su determinante cerca de cero mientras su número de condición no cambia.
- **Artefacto:** Módulo de determinante Spectra v5 con un benchmark explícito anti-cofactores.
- **Ramas:** [[linear-algebra/determinants-volume-and-orientation/index|Determinantes, Volumen y Orientación]]

### v6 — Productos internos, normas y ortogonalidad

- **Módulos:** Producto interno abstracto, normas L1/L2/L∞/Frobenius, ángulo y similaridad coseno, Gram-Schmidt clásico y modificado, matrices ortogonales.
- **Teoremas:** Desigualdad de Cauchy-Schwarz; Pitágoras para vectores ortogonales; las matrices ortogonales son isometrías.
- **Invariante:** Valen Cauchy-Schwarz y la desigualdad triangular; las matrices ortogonales preservan la norma 2; ‖QᵀQ − I‖ se mantiene bajo una tolerancia declarada dependiente del algoritmo.
- **Modo de fallo numérico:** Gram-Schmidt clásico perdiendo ortogonalidad sobre columnas casi dependientes mientras el modificado sobrevive.
- **Artefacto:** Kit de ortogonalidad Spectra v6 que mide la pérdida de ortogonalidad en vez de asumirla nula.
- **Ramas:** [[linear-algebra/inner-products-norms-and-orthogonality/index|Productos Internos, Normas y Ortogonalidad]]

### v7 — Proyección, mínimos cuadrados y QR

- **Módulos:** Proyección ortogonal sobre un subespacio, matrices de proyección, ecuaciones normales, QR por Gram-Schmidt y Householder, mínimos cuadrados vía QR.
- **Teoremas:** Existencia y unicidad de la proyección ortogonal; ecuaciones normales de mínimos cuadrados; estabilidad regresiva de Householder QR.
- **Invariante:** P² = P; P = Pᵀ; el residuo es ortogonal al espacio columna; QR le gana a las ecuaciones normales con entradas mal condicionadas.
- **Modo de fallo numérico:** Las ecuaciones normales elevando al cuadrado el número de condición y destruyendo la mitad de los dígitos disponibles.
- **Artefacto:** Motor de mínimos cuadrados Spectra v7 con un estudio de condicionamiento lado a lado.
- **Ramas:** [[linear-algebra/projections-least-squares-and-qr/index|Proyecciones, Mínimos Cuadrados y QR]]

### v8 — Realidad numérica

- **Módulos:** Épsilon de máquina, normas matriciales inducidas, número de condición y su estimación, error hacia adelante y hacia atrás, cancelación catastrófica, la política de tolerancias del proyecto.
- **Teoremas:** Análisis de error regresivo de la sustitución; el número de condición como cota de amplificación del error.
- **Invariante:** Toda comparación numérica declara tolerancia, norma y justificación en términos de ε y del número de condición.
- **Modo de fallo numérico:** La matriz de Hilbert: una solución calculada completamente equivocada mientras todos los residuos parecen aceptables.
- **Artefacto:** Kernel numérico Spectra v8, aplicado retroactivamente desde v0.
- **Ramas:** [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]]

### v9 — Autovalores y autovectores

- **Módulos:** Direcciones invariantes, polinomio característico, power iteration, iteración inversa, algoritmo QR, multiplicidad algebraica y geométrica, matrices defectivas.
- **Teoremas:** Existencia de autovalor sobre ℂ; multiplicidad geométrica ≤ algebraica; la similaridad preserva el espectro.
- **Invariante:** ‖Av − λv‖ se mantiene dentro de la tolerancia; traza(A) es la suma de autovalores; det(A) es su producto; matrices similares comparten autovalores.
- **Modo de fallo numérico:** Calcular autovalores desde el polinomio característico y ver moverse las raíces bajo redondeo.
- **Artefacto:** Eigensolver Spectra v9 con reporte de convergencia y residuo.
- **Ramas:** [[linear-algebra/eigenvalues-eigenvectors-and-diagonalization/index|Autovalores, Autovectores y Diagonalización]]

### v10 — Diagonalización, teorema espectral y formas cuadráticas

- **Módulos:** Condiciones de diagonalizabilidad, teorema espectral para matrices simétricas, diagonalización ortogonal, formas cuadráticas, definitud, Cholesky, ejes principales.
- **Teoremas:** Teorema espectral para matrices simétricas reales; criterio de Sylvester; caracterización variacional del cociente de Rayleigh.
- **Invariante:** Simétrica implica autovalores reales y base ortonormal de autovectores; ‖A − QΛQᵀ‖ dentro de tolerancia; Cholesky tiene éxito exactamente cuando A es definida positiva.
- **Modo de fallo numérico:** Una matriz definida positiva en aritmética exacta que falla Cholesky tras redondear cerca del borde de definitud.
- **Artefacto:** Eigensolver simétrico Spectra v10 más un oráculo de definitud por Cholesky.
- **Ramas:** [[linear-algebra/symmetric-matrices-spectral-theorem-and-quadratic-forms/index|Matrices Simétricas, Teorema Espectral y Formas Cuadráticas]]

### v11 — Descomposición en Valores Singulares

- **Módulos:** SVD desde cero, relación con los autovalores de AᵀA y AAᵀ, lectura geométrica rotar-escalar-rotar, pseudoinversa, rango numérico, los cuatro subespacios desde U y V.
- **Teoremas:** Existencia de la SVD para toda matriz real; los valores singulares son las raíces de los autovalores de AᵀA.
- **Invariante:** ‖A − UΣVᵀ‖ dentro de tolerancia; U y V ortogonales; valores singulares no negativos y ordenados; cond₂(A) = σ_max / σ_min.
- **Modo de fallo numérico:** Formar AᵀA explícitamente y perder la mitad de los dígitos de los valores singulares chicos.
- **Artefacto:** SVD Spectra v11, la pieza técnica más importante de este atlas.
- **Ramas:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]]

### v12 — Aproximación de rango bajo, PCA y compresión

- **Módulos:** SVD truncada, Eckart-Young, error de aproximación contra k, centrado de datos, PCA vía SVD, varianza explicada, compresión de imágenes.
- **Teoremas:** Teorema de Eckart-Young-Mirsky para las normas espectral y de Frobenius.
- **Invariante:** ‖A − A_k‖₂ = σ_{k+1} exactamente, así que el error de truncamiento se conoce antes de truncar; las componentes de PCA son ortonormales.
- **Modo de fallo numérico:** Correr PCA sobre datos sin centrar y recuperar la media como primera componente.
- **Artefacto:** Toolkit de rango bajo Spectra v12 con un estudio de error contra k sobre una imagen sintética con seed.
- **Ramas:** [[linear-algebra/singular-value-decomposition-and-low-rank-structure/index|Descomposición en Valores Singulares y Estructura de Rango Bajo]]

### v13 — Laboratorio de geometría en dimensión alta

- **Módulos:** Distribución de ángulos de vectores aleatorios contra la dimensión, concentración del volumen cerca de la cáscara, concentración de distancias, consecuencias para nearest neighbour, proyecciones Johnson-Lindenstrauss.
- **Teoremas:** Lema de Johnson-Lindenstrauss; concentración de la norma de un vector gaussiano aleatorio.
- **Invariante:** Cada afirmación viene con el experimento con seed que la mide y, cuando es razonable, la cota teórica que debería cumplir.
- **Modo de fallo numérico:** La búsqueda de vecino más cercano volviéndose irrelevante cuando (max − min)/min colapsa hacia cero.
- **Artefacto:** Laboratorio de medición Spectra v13: ninguna afirmación sin un número reproducible.
- **Ramas:** [[linear-algebra/high-dimensional-geometry-and-the-failure-of-intuition/index|Geometría en Dimensión Alta y el Fracaso de la Intuición]]

### v14 — Motor de embeddings y retrieval semántico

- **Módulos:** Vector store, normalización, scoring por coseno y producto interno, búsqueda exacta por fuerza bruta, reducción de dimensionalidad por SVD, índice por proyección aleatoria o clustering, recall@k.
- **Teoremas:** Equivalencia entre ranking coseno y euclídeo sobre la esfera unitaria; cotas de distorsión de la proyección aleatoria.
- **Invariante:** Recall@k siempre se mide contra la búsqueda exacta; sobre vectores normalizados el ranking por coseno y el euclídeo coinciden, y se exige la demostración de esa equivalencia.
- **Modo de fallo numérico:** Un índice aproximado cuyo speedup se reporta sin el recall que costó.
- **Artefacto:** Motor de retrieval Spectra v14 sin ninguna dependencia de álgebra lineal. Cierra el arco que originó el atlas.
- **Ramas:** [[linear-algebra/embeddings-similarity-and-semantic-geometry/index|Embeddings, Similaridad y Geometría Semántica]]

### v15 — Conciencia de sparse y gran escala

- **Módulos:** Almacenamiento CSR y CSC, producto matriz-vector sparse, Jacobi y Gauss-Seidel, gradiente conjugado para el caso simétrico definido positivo, subespacios de Krylov como concepto.
- **Teoremas:** Convergencia del gradiente conjugado en a lo sumo n pasos en aritmética exacta, y por qué esa garantía se disuelve en punto flotante.
- **Invariante:** Un producto sparse coincide con su equivalente denso dentro de tolerancia; el gradiente conjugado reduce monótonamente la A-norma del error.
- **Modo de fallo numérico:** El fill-in convirtiendo una factorización sparse en densa y agotando la memoria.
- **Artefacto:** Módulo sparse Spectra v15, introductorio en alcance y explícito al respecto.
- **Ramas:** [[linear-algebra/linear-systems-elimination-and-factorization/index|Sistemas Lineales, Eliminación y Factorización]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]]

### v16 — Verificación, demostración y el puente hacia adelante

- **Módulos:** Suite completa de property-based tests sobre todos los invariantes del atlas, verificación diferencial contra NumPy y LAPACK, tests de estabilidad sobre matrices patológicas, registro ejecutable de invariantes, un conjunto chico de demostraciones en Lean 4.
- **Teoremas:** Un subconjunto seleccionado formalizado en Lean 4, elegido por valor pedagógico y no por dificultad.
- **Invariante:** Todo invariante registrado tiene un test que corre; toda comparación con oráculo declara su tolerancia y su justificación.
- **Modo de fallo numérico:** Un invariante que solo pasa porque se ensanchó su tolerancia hasta que pasó.
- **Artefacto:** Harness de verificación Spectra v16 y el documento puente hacia Mathematics Atlas II: la derivada como mejor aproximación lineal.
- **Ramas:** [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]] · [[linear-algebra/mathematical-language-notation-and-proof/index|Lenguaje Matemático, Notación y Demostración]]

## Stack y restricciones

- TypeScript como lenguaje canónico de implementación.
- Vitest con property-based testing vía fast-check.
- Python con NumPy y SciPy **solo** como oráculo de verificación diferencial y para generar fixtures, siempre declarado como tal.
- Lean 4 para un conjunto chico y seleccionado de demostraciones formalizadas, en el mismo rol que TLA+ en el Payments Atlas: una demostración de rigor, no el medio principal.
- React y Vite solo para visualizadores geométricos interactivos donde aporten realmente.
- Docker Compose solo si algún lab lo requiere.

Cero librerías de álgebra lineal dentro de Spectra. Todo corre localmente. Cero servicios pagos. Cero GPU.

## Formato del reporte de verificación

```text
theorem
statement
proof status (proved / cited / deferred)
implementation
property tests
oracle comparison
condition number range tested
observed error
declared tolerance
failure cases found
```

**Conecta con:** [[linear-algebra/start-here|Empezá por acá]] · [[linear-algebra/invariant-registry|Registro de invariantes]] · [[linear-algebra/numerical-linear-algebra-stability-and-verification/index|Álgebra Lineal Numérica, Estabilidad y Verificación]]
