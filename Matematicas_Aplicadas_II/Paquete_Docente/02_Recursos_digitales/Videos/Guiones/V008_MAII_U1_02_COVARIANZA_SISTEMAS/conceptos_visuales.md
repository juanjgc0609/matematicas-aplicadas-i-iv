# Conceptos visuales — V008

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 1 — Tres sensores, seis equipos, una pregunta

- **Estado inicial:** Tabla vacía con seis filas y tres columnas.
- **Acción:** Aparece una tabla de seis equipos con tres columnas. La tabla se transforma en una matriz X: filas = equipos, columnas = variables. Cada columna conserva su etiqueta y unidad. Un recorrido visual sigue una fila y luego una columna para que no se confundan observaciones y variables. Pausa de predicción de ~2 s tras «¿Y el consumo?».
- **Cámara y composición:** Plano fijo frontal sobre la tabla; el recorrido por una fila y luego por una columna se marca con un resaltado, sin movimiento de cámara.
- **Técnica candidata:** Manim 2D (Table que se convierte en Matrix)
- **Qué debe inferirse:** Una matriz de datos organiza observaciones; no es automáticamente una transformación geométrica.
- **Fidelidad:** Datos sintéticos de ejercicio, no mediciones reales de una empresa. Unidades: °C, mm/s y kWh, según el ejemplo del material.

### Escena 2 — Antes de comparar, centrar

- **Estado inicial:** Los datos originales y sus medias permanecen visibles.
- **Acción:** La tabla se desplaza a una gráfica de puntos por variable. Una línea horizontal marca la media de cada columna. Los puntos se trasladan verticalmente para mostrar desviaciones respecto de la media; las unidades originales permanecen indicadas. La matriz centrada aparece después de la operación, no antes.
- **Cámara y composición:** Tres gráficas de puntos en fila con ejes propios; la cámara no se mueve mientras los puntos bajan o suben hasta la línea de la media.
- **Técnica candidata:** Gráfico de datos animado en Manim (Axes y Dot)
- **Qué debe inferirse:** Centrar convierte valores absolutos en desviaciones comparables dentro de cada variable.
- **Fidelidad:** Centrado por columna; no estandarizar todavía. La media muestral no es una constante física universal.

### Escena 3 — La covarianza pregunta si dos variables se acompañan

- **Estado inicial:** Se ven las desviaciones centradas de dos columnas.
- **Acción:** Se eligen dos columnas centradas. En cada fila se muestra el producto de desviaciones; productos positivos y negativos se suman y la suma se divide entre n−1. Luego se llena una matriz simétrica; la diagonal se diferencia visualmente de los términos cruzados.
- **Cámara y composición:** Plano fijo; la columna de productos crece junto a las dos columnas centradas y luego se condensa en la matriz S.
- **Técnica candidata:** Manim 2D (columnas de productos coloreadas por signo y Matrix simétrica)
- **Qué debe inferirse:** La covarianza muestra dirección de asociación lineal en la muestra, pero depende de escala y unidades.
- **Fidelidad:** Covarianza muestral con ddof=1. Las unidades de cada entrada son el producto de las unidades de sus dos variables.

### Escena 4 — Correlación: la misma asociación en una escala común

- **Estado inicial:** La matriz S de la escena anterior permanece.
- **Acción:** Los mismos puntos se reescalan a una vista normalizada. Una nube ascendente se contrasta con el coeficiente r. Se resalta que las unidades desaparecen del valor de correlación, pero no aparece ninguna flecha causal entre variables.
- **Cámara y composición:** Dos diagramas de dispersión normalizados lado a lado; la cámara permanece fija mientras los ejes se reescalan.
- **Técnica candidata:** Gráfico de datos (dispersión normalizada) en Manim
- **Qué debe inferirse:** La correlación facilita comparar fuerza y signo de asociaciones lineales; no identifica mecanismos causales.
- **Fidelidad:** Valores reproducibles con la matriz sintética del Cuaderno 3. No inferir causalidad ni generalizar a población.

### Escena 5 — Otra matriz: un balance que debe cerrarse

- **Estado inicial:** Las columnas de sensores desaparecen; aparece un sistema Ax=b.
- **Acción:** La tabla de datos se pliega en una red de tres ecuaciones, con nodos x1,x2,x3. La matriz de coeficientes se muestra como conexiones del balance. Se resuelve el ejemplo pequeño y se deja claro que no es el mismo X de las mediciones.
- **Cámara y composición:** Plano fijo; la red de tres nodos a la izquierda y el sistema Ax=b a la derecha, sin desplazamiento de cámara.
- **Técnica candidata:** Manim 2D (Graph de tres nodos y MathTex)
- **Qué debe inferirse:** La matriz de coeficientes codifica relaciones simultáneas y el vector solución debe satisfacerlas.
- **Fidelidad:** Ejemplo algebraico de sistema lineal del material. No atribuir unidades físicas que no están definidas.

### Escena 6 — Aproximar una solución y medir el residuo

- **Estado inicial:** La solución exacta x=(5,5,5) se deja como referencia tenue.
- **Acción:** Se ve una iteración por fila. Jacobi actualiza simultáneamente; Gauss–Seidel actualiza en secuencia y reutiliza componentes nuevas. Al final, un vector de flechas residuales se reduce. Una barra indica ||Ax−b||, sin confundirla con el error verdadero de x.
- **Cámara y composición:** Plano fijo; la tabla de iteraciones crece hacia abajo y una barra de residuo se encoge a su derecha.
- **Técnica candidata:** Manim 2D (Table incremental y barra de residuo)
- **Qué debe inferirse:** Los métodos iterativos aproximan; el residuo mide satisfacción del sistema, mientras condicionamiento mide sensibilidad.
- **Fidelidad:** No presentar residuo pequeño como garantía universal de error pequeño si A está mal condicionada. La dominancia diagonal estricta del ejemplo da una condición suficiente útil para convergencia de Jacobi.

### Escena 7 — Cuando la matriz viene de un fenómeno: la aleta

- **Estado inicial:** Los paneles del sistema 3×3 y del residuo de la escena anterior se reducen a un costado.
- **Acción:** Una barra horizontal sale de una pared caliente; un degradado de color muestra la temperatura, que baja hacia la punta. La barra se divide en tramos con nodos. Se destaca un nodo y sus dos vecinos con arcos; al lado se arma fila a fila la matriz, y las entradas fuera de la banda aparecen como ceros atenuados. Pausa de ~2 s tras «cada punto queda ligado solo a sus dos vecinos».
- **Cámara y composición:** Plano fijo; la aleta ocupa la mitad superior y la matriz se construye en la mitad inferior derecha.
- **Técnica candidata:** Manim 2D (barra con degradado, nodos y Matrix con entradas atenuadas)
- **Qué debe inferirse:** Discretizar un fenómeno continuo produce sistemas grandes con estructura; cada fila expresa un balance local de energía.
- **Fidelidad:** Aleta de aluminio del Cuaderno 3, §6: k=200 W/(m·K), h=25 W/(m²·K), diámetro 5 mm, punta aislada. La diferencia centrada tiene error de orden h²; no presentar la matriz como exacta respecto de la ecuación diferencial.

### Escena 8 — Aprovechar la estructura o pagar por ignorarla

- **Estado inicial:** El patrón tridiagonal de la escena 7.
- **Acción:** Dos carriles. Arriba, contadores de iteraciones de Jacobi y Gauss–Seidel avanzan mientras una curva del error baja muy despacio en escala logarítmica. Abajo, el algoritmo de Thomas barre la banda hacia abajo (eliminación) y luego hacia arriba (sustitución) en dos pasadas. Al final, dos bloques de memoria comparan 72 MB con 72 kB. Pausa de ~2 s tras «Haz tu apuesta».
- **Cámara y composición:** Plano fijo dividido en dos carriles horizontales; el cierre muestra los dos bloques de memoria en el centro.
- **Técnica candidata:** Manim 2D (Axes con escala logarítmica, contadores y barrido de la banda)
- **Qué debe inferirse:** La estructura decide el método: los iterativos simples convergen despacio en mallas finas, y la eliminación por bandas es directa y barata.
- **Fidelidad:** Número de iteraciones estimado con log(10⁻⁶)/log ρ, no contado en una corrida concreta. ρ_GS=ρ_J² vale para esta matriz tridiagonal. Los tiempos de cómputo dependen del equipo: no mostrar milisegundos como cifras absolutas.

### Escena 9 — Tres orígenes para una misma notación

- **Estado inicial:** Los tres objetos aparecen simultáneamente.
- **Acción:** Tres paneles se alinean: la matriz de datos X, el sistema Ax=b de 3×3 y el patrón tridiagonal de la aleta. Una misma multiplicación se ilumina en los tres, con etiquetas y unidades distintas. Al final la cámara se acerca al patrón de la aleta, que se transforma en el patrón de cinco diagonales de una placa. Rótulo: «Simulador de sistemas lineales · Laboratorio 1: placa disipadora».
- **Cámara y composición:** Tríptico fijo de tres paneles; al final la cámara se acerca al panel de la aleta.
- **Técnica candidata:** Manim 2D (tres paneles sincronizados y transformación de patrones de dispersión)
- **Qué debe inferirse:** La notación común no elimina la semántica del modelo, y la estructura de la matriz es parte del modelo.
- **Fidelidad:** No transferir causalidad desde correlación. El simulador de sistemas lineales usa la misma aleta; la placa del Laboratorio 1 es bidimensional, su matriz tiene cinco diagonales no nulas y no se identifica con la de la aleta.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
