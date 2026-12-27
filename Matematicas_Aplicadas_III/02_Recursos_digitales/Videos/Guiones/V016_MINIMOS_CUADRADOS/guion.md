# V016 — Cuando una aproximación se convierte en una proyección

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U2  
**ID curricular:** `VID-MAIII-U2-01`  
**Resultado de aprendizaje:** RA2; RA3  
**Cuadernos:** Cuaderno 04 (mínimos cuadrados y proyecciones); Cuaderno 05 (ajuste de datos y validación)  
**Laboratorio:** Laboratorio 2 — Proyecciones, ajuste y validación (demanda eléctrica horaria: regresión armónica con QR, validación temporal y residuos)  
**Entregas:** Entrega 3 — Ortogonalidad, proyecciones y QR; Entrega 4 — Mínimos cuadrados, ajuste y validación  
**Simuladores:** `simulador_proyeccion.html`; `simulador_proyecciones_ajuste.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 1020 palabras; 7,03 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Cuando un sistema tiene más ecuaciones que incógnitas, las mediciones no siempre pueden satisfacerse exactamente. ¿Qué significa, geométricamente, escoger la mejor respuesta? Seguiremos el mismo vector de observaciones desde los puntos del plano hasta un espacio de tres dimensiones. Allí veremos que mínimos cuadrados no “promedia errores” de manera misteriosa: proyecta un vector sobre el espacio de predicciones posibles y deja un residuo perpendicular.

## Propósito didáctico

Que el estudiante reconozca mínimos cuadrados como la proyección ortogonal del vector de observaciones sobre el espacio columna, derive las ecuaciones normales desde la perpendicularidad y desde la minimización, justifique QR como ruta numérica más estable y use la validación para decidir la complejidad del modelo, con el ejemplo canónico del Cuaderno 04 y el experimento sintético del Cuaderno 05.

## Escena 1 — Tres observaciones que ninguna recta puede satisfacer

**Narración**

Tomemos tres observaciones: cuando la entrada vale uno, la salida observada es dos; cuando vale cero, la salida es menos uno; y cuando vale menos uno, la salida vuelve a ser dos. Son datos sintéticos, elegidos para que podamos seguir cada número sin confundir el ejemplo con una medición experimental.

Busquemos una recta. ¿Puede pasar por los tres puntos? No. Si intentamos ajustar primero dos, el tercero queda fuera; si movemos la recta para acercarnos al tercero, cambian los otros dos residuos. La pregunta ya no es cómo resolver tres ecuaciones exactamente, sino qué recta deja el menor error total.

Sumar los residuos con signo permitiría que uno positivo cancelara a otro negativo. Por eso usaremos cuadrados: cada desviación contribuye de manera no negativa y las desviaciones grandes pesan más.

**Dirección visual**

Abrir con el plano cartesiano vacío. Colocar, uno a uno, los puntos `(1,2)`, `(0,-1)` y `(-1,2)`. Dibujar dos rectas que pasan por pares distintos y dejar visible que ninguna pasa por los tres. Probar una recta horizontal `y=1` pero no llamarla todavía óptima. Al final, dibujar segmentos verticales desde cada punto a esa recta, con signos `+1`, `−2`, `+1`. Mantener el sistema x-y y sus escalas fijos.

**Formulación y datos en pantalla**

Puntos (1,2), (0,−1), (−1,2). Rectas por pares: y=3x−1; y=−3x−1; y=2. Recta de prueba y=1 con residuos observado − predicho = +1, −2, +1.

**Qué debe comprenderse**

Que ninguna recta satisface las tres observaciones y que hace falta un criterio global de error.

**Fidelidad**

Datos sintéticos elegidos para seguir cada número; y = 1 no se llama óptima todavía.

## Escena 2 — El mismo ajuste visto como un vector en R³

**Narración**

Ahora no cambiaremos los datos; cambiaremos la forma de mirarlos. En vez de guardar las tres salidas en tres puntos separados, las reunimos en un vector: dos, menos uno, dos. Ese vector vive en el espacio de observaciones, que aquí es erre tres.

Toda recta del modelo tiene dos parámetros: una ordenada al origen y una pendiente. La matriz de diseño contiene una columna de unos y otra con las entradas uno, cero y menos uno. Al multiplicarla por un vector de parámetros obtenemos las tres predicciones simultáneamente.

Las predicciones posibles son combinaciones de las dos columnas de esa matriz. Como son independientes, generan un plano que pasa por el origen dentro de erre tres. Nuestro vector de datos no está en ese plano: por eso no existe una solución exacta. La mejor predicción será el punto del plano más cercano al vector observado.

**Dirección visual**

Retirar los ejes x-y y rotular la transición: «misma información; otro espacio». Construir tres ejes `Observación 1`, `Observación 2`, `Observación 3`. Mostrar `A=[[1,1],[1,0],[1,-1]]`, separar sus columnas `c₁=(1,1,1)` y `c₂=(1,0,−1)`, y barrer todas sus combinaciones lineales hasta formar el plano `C(A)`. Colocar `b=(2,−1,2)` fuera del plano. No mezclar estos ejes con la entrada x ni la salida y del gráfico anterior.

**Formulación y datos en pantalla**

A=[[1,1],[1,0],[1,−1]]; c₁=(1,1,1), c₂=(1,0,−1); C(A)={αc₁+βc₂}; b=(2,−1,2) ∉ C(A).

**Qué debe comprenderse**

Que las predicciones posibles forman un plano en R³ y que b no está en él.

**Fidelidad**

Los ejes son Observación 1, 2 y 3; no se mezclan con la entrada x ni con la salida y del gráfico anterior.

## Escena 3 — La proyección y el residuo perpendicular

**Narración**

Imaginemos una esfera centrada en el vector observado. Empezamos con radio cero y lo hacemos crecer. La esfera toca el plano por primera vez en un único punto: esa tangencia es la proyección, la mejor predicción posible.

En este ejemplo, los parámetros son uno y cero. La proyección es el vector uno, uno, uno. El residuo —definido aquí como observado menos proyectado— es uno, menos dos, uno. No es un vector cualquiera: es perpendicular al plano. Por eso su producto interno con cada columna de la matriz es cero.

La norma del residuo es la distancia mínima; su cuadrado es seis. Si nos moviéramos a cualquier otro punto del plano, aparecería una componente adicional dentro del plano y la distancia total sería mayor. Es Pitágoras trabajando en el espacio de observaciones.

**Dirección visual**

La esfera crece desde `b` hasta su primera tangencia con el plano en `p=(1,1,1)`, con radio √6≈2.449. Dibujar `r=b−p=(1,−2,1)` desde p hasta b, perpendicular al plano. Mostrar después el normal `n=(1,−2,1)` —coincide con r en este ejemplo— y los dos productos internos nulos. Panel lateral: `x̂=(1,0)`, `p=(1,1,1)`, `r=(1,−2,1)`, `||r||²=6`, `Aᵀr=(0,0)`. Incluir una miniatura del gráfico x-y: la recta `y=1` y los mismos residuos verticales. La miniatura se etiqueta «vista de datos»; el 3D se etiqueta «espacio de observaciones».

**Formulación y datos en pantalla**

x̂=(1,0); p=Ax̂=(1,1,1); r=b−p=(1,−2,1); radio de tangencia ‖r‖₂=√6≈2.449; ‖r‖²=6; n ∥ (1,−2,1); Aᵀr=(0,0); en la vista de datos la recta es y=1.

**Qué debe comprenderse**

Que la primera tangencia de la esfera es la proyección y que el residuo es normal al plano.

**Fidelidad**

La esfera crece hasta el primer contacto; contraerla mostraría el último contacto. Proyección en R³ y ajuste 2D son vistas distintas del mismo cálculo.

## Escena 4 — De la geometría a la suma de cuadrados

**Narración**

La perpendicularidad no es solamente una imagen bonita. Nos da una condición algebraica. El residuo tiene producto interno cero con todas las columnas de la matriz; escrito de una vez, eso es A transpuesta por el residuo igual a cero.

Sustituimos el residuo por datos observados menos predicciones y obtenemos las ecuaciones normales. Pero hay otra puerta de entrada: escribimos la suma de residuos cuadrados como una función de los dos parámetros. Sus curvas de nivel son elipses; el centro de esas curvas es el mínimo. Allí el gradiente de la función se anula y llegamos a la misma ecuación.

Así conectamos tres objetos: el vector observado, su proyección sobre el espacio columna y el mínimo de una función de dos parámetros. Son representaciones distintas de una misma decisión.

**Dirección visual**

Partir del ángulo recto y escribir `Aᵀr=0`, luego `Aᵀ(b−Ax̂)=0` y finalmente `AᵀA x̂=Aᵀb`. En una segunda cámara —ahora en el espacio de parámetros `(intercepto, pendiente)`— dibujar `φ(θ)=½||Aθ−b||²` con curvas de nivel cerradas y marcar `x̂=(1,0)` en el centro. No llamar descenso de gradiente a este razonamiento: aquí se muestra la condición geométrica y analítica del óptimo.

**Formulación y datos en pantalla**

Aᵀr=0 ⇒ AᵀAx̂=Aᵀb con AᵀA=diag(3,2), Aᵀb=(3,0). φ(θ)=½‖Aθ−b‖²=3+½[3(θ₀−1)²+2θ₁²]; mínimo φ=3 en (1,0). Niveles φ=3.5, 4, 5, 7 con semiejes (0.577, 0.707), (0.816, 1), (1.155, 1.414), (1.633, 2).

**Qué debe comprenderse**

Que perpendicularidad y gradiente nulo conducen a la misma ecuación.

**Fidelidad**

No se llama descenso de gradiente a la derivación; se muestra la condición de óptimo.

## Escena 5 — Por qué QR importa después de encontrar el óptimo

**Narración**

Las ecuaciones normales describen el óptimo, pero formar la matriz A transpuesta por A puede empeorar el condicionamiento: el número de condición en norma dos se eleva al cuadrado cuando las columnas tienen rango completo.

Por eso el cuaderno compara esa ruta con la factorización QR. La matriz se escribe como Q por R: las columnas de Q son ortonormales y R es triangular superior. En lugar de resolver directamente las ecuaciones normales, resolvemos un sistema triangular con Q transpuesta por los datos como lado derecho.

La geometría de la proyección no cambia. Lo que cambia es la estabilidad de la ruta de cálculo. QR no cura un problema mal condicionado, pero evita agravar innecesariamente el problema al formar A transpuesta por A.

**Dirección visual**

Mostrar dos rutas desde el mismo conjunto de datos: `AᵀA x=Aᵀb` y `A=QR → Rx=Qᵀb`. Usar la matriz de la celda comparar_qr del Cuaderno 04, `A=[[1,1],[1,1+ε],[1,1−ε],[1,1+2ε]]`, y cerrar el ángulo entre columnas: ε=0.5 → ángulo 24.1°, κ(A)=4.94, κ(AᵀA)=24.4; ε=0.08 → 4.92°, 23.32 y 543.8; ε=0.01 → 0.64°, 179.8 y 3.23×10⁴; ε=0.001 → 0.064°, 1790 y 3.20×10⁶. No afirmar que QR hace bien condicionado a un problema intrínsecamente sensible.

**Formulación y datos en pantalla**

κ₂(AᵀA)=κ₂(A)² con rango completo. A=[[1,1],[1,1+ε],[1,1−ε],[1,1+2ε]] (celda comparar_qr del Cuaderno 04): ε=0.5 → 24.1°, κ(A)=4.94, κ(AᵀA)=24.4; ε=0.08 → 4.92°, 23.32, 543.8; ε=0.01 → 0.64°, 179.8, 3.23×10⁴; ε=0.001 → 0.064°, 1790, 3.20×10⁶.

**Qué debe comprenderse**

Que formar AᵀA eleva al cuadrado la condición y que QR evita ese agravamiento.

**Fidelidad**

QR no cura un problema intrínsecamente mal condicionado; solo evita empeorarlo al formar AᵀA.

## Escena 6 — La familia de curvas también cambia el ajuste

**Narración**

Hasta ahora hemos elegido una recta. Pero la forma del modelo también es una decisión. Si agregamos columnas con potencias de la entrada, podemos ajustar una parábola o un polinomio de mayor grado. El modelo sigue siendo lineal respecto de sus coeficientes, aunque la curva sea no lineal respecto de la entrada.

Con más flexibilidad, el error de entrenamiento puede bajar. Pero eso no demuestra que el modelo describa mejor el fenómeno. Una curva demasiado compleja puede seguir el ruido de los datos que ya vio y fallar cuando recibe observaciones nuevas.

**Dirección visual**

Mantener un conjunto sintético reproducible generado en el Cuaderno 5. Mostrar una recta, un cúbico y un polinomio de grado ocho sobre los mismos puntos. Separar visualmente error de entrenamiento y error de validación; la complejidad aumenta, pero la calidad predictiva no mejora necesariamente.

**Formulación y datos en pantalla**

Datos sintéticos: x=linspace(−2,2,80), y=sin(1.4x)+0.12·ruido, semilla 77; se dibujan solo los 48 puntos de entrenamiento. Grados 1, 3 y 8; MSE de entrenamiento 0.1569, 0.0145 y 0.0124.

**Qué debe comprenderse**

Que más flexibilidad reduce el error de entrenamiento pero no garantiza generalizar.

**Fidelidad**

El modelo es lineal en los coeficientes aunque la curva no sea lineal en x; no se atribuye significado físico a la curva sintética.

## Escena 7 — La validación revela lo que el ajuste no ve

**Narración**

En el experimento reproducible del cuaderno, los datos se generan a partir de una función seno con ruido. Se separan en entrenamiento, validación y prueba. Los modelos se ajustan únicamente con entrenamiento; la validación ayuda a seleccionar la complejidad y el conjunto de prueba queda reservado para una evaluación final.

En esta realización, el modelo cúbico obtiene un error de validación menor que la recta y ligeramente menor que el polinomio de grado ocho. El polinomio de grado ocho ajusta mejor los datos de entrenamiento, pero no gana cuando aparecen datos que no participaron en el ajuste.

No es una ley universal que los polinomios cúbicos sean mejores. Es una demostración de que el error que minimizamos depende del conjunto que utilizamos, y que necesitamos evidencia separada para hablar de generalización.

**Dirección visual**

Reproducir exactamente `x=linspace(−2,2,80)`, `y=sin(1.4x)+0.12·ruido`, semilla 77, división en dos pasos con `random_state=12` (`test_size=0.4` y luego `0.5`: 48/16/16 puntos), modelo `make_pipeline(PolynomialFeatures(grado, include_bias=False), StandardScaler(), LinearRegression())` y grados 1, 3 y 8. Identificar entrenamiento, validación y prueba con símbolos distintos. Mostrar MSE de cada conjunto; los números exactos quedan en pantalla, no se leen todos en voz alta. Etiquetar claramente que los datos son sintéticos.

**Formulación y datos en pantalla**

Partición en dos pasos con random_state=12 (test_size=0.4 y luego 0.5): 48/16/16. Modelo make_pipeline(PolynomialFeatures(grado, include_bias=False), StandardScaler(), LinearRegression()). MSE entrenamiento/validación/prueba: grado 1 0.1569/0.1512/0.1749; grado 3 0.0145/0.0117/0.0207; grado 8 0.0124/0.0133/0.0218.

**Qué debe comprenderse**

Que la elección de complejidad depende de datos que no participaron en el ajuste.

**Fidelidad**

Resultado de una realización concreta, no una ley; las cifras de la tabla no se leen todas en voz alta.

## Escena 8 — Una proyección explica la mejor aproximación; la validación decide si confiar

**Narración**

La geometría nos enseñó qué significa la mejor aproximación dentro de una familia lineal: proyectar el vector de datos sobre el espacio de predicciones posibles. La factorización QR nos dio una ruta numérica más estable para calcularla. Y la validación nos recordó que minimizar el error observado no garantiza predecir bien lo que todavía no hemos visto.

En el simulador de proyección podrás mover el vector de datos y el plano, y explorar cómo se mueve la proyección. En las Entregas tres y cuatro se amplía el trabajo hacia la construcción y validación de modelos. En el Laboratorio dos aplicarás estas ideas a la demanda eléctrica de un edificio y elegirás el modelo con validación temporal. La pregunta no es solo qué curva se ajusta mejor; es qué criterio minimiza, qué información conserva y qué evidencia permite confiar en ella.

**Dirección visual**

Volver brevemente a la proyección 3D y luego al conjunto de datos dividido. Cerrar con la secuencia `datos → espacio de predicciones → proyección → validación`. Dejar en pantalla: «¿Qué evidencia tienes de que el ajuste generaliza?».

**Formulación y datos en pantalla**

Secuencia «datos → espacio de predicciones → proyección → validación». simulador_proyeccion.html: controles de b (bₓ, bᵧ, b_z), inclinación θ y cizalla s del plano. Pregunta final: «¿Qué evidencia tienes de que el ajuste generaliza?».

**Qué debe comprenderse**

Que la proyección define el ajuste y la validación informa la confianza.

**Fidelidad**

La exploración se remite al simulador de proyección, a las Entregas 3 y 4 y al Laboratorio 2 (demanda eléctrica con validación temporal).

## Notas de fidelidad y límites

- Ejemplo canónico compartido con el Cuaderno 04: `A=[[1,1],[1,0],[1,-1]]`, `b=[2,-1,2]`; `AᵀA=diag(3,2)`, `Aᵀb=(3,0)`, `x̂=(1,0)`, `p=(1,1,1)`, `r=(1,-2,1)`, `Aᵀr=(0,0)`, `‖r‖²=6`. En la vista de datos, los puntos son (1,2), (0,−1), (−1,2) y la recta ajustada `y=1`.
- La esfera centrada en b crece desde radio cero; su primer contacto con el plano ocurre en p con radio √6.
- `κ₂(AᵀA)=κ₂(A)²` cuando A tiene rango completo; las cifras de la escena 5 son las de la celda `comparar_qr` del Cuaderno 04.
- Experimento de validación del Cuaderno 05: semilla 77, 80 puntos, partición en dos pasos con `random_state=12` (48/16/16), tubería `PolynomialFeatures` + `StandardScaler` + `LinearRegression`. El grado 3 gana en validación en esta realización; no es una regla general.
- Simuladores: `simulador_proyeccion.html` (Cuaderno 04: b, p y r en R³) para la proyección; `simulador_proyecciones_ajuste.html` (Cuaderno 05: ajuste de rectas con ruido) para la vista de datos de la escena 1.
- Es el episodio más largo de la serie; si el montaje exige recortar, las candidatas son la segunda frase del segundo párrafo de la escena 1 y el último párrafo de la escena 7, sin eliminar ideas.
- El Laboratorio 2 compara ecuaciones normales y QR con monomios de grado alto y elige el número de armónicos con validación temporal; la narración solo lo anuncia en el cierre.

### Duración orientativa

La narración suma 999 palabras: 6,89 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
