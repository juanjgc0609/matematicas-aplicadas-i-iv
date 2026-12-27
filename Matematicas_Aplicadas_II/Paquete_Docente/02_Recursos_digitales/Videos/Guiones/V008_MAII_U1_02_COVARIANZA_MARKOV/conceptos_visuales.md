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

### Escena 7 — Una matriz de transición no es un sistema de balance

- **Estado inicial:** Nodos de estado sin probabilidades.
- **Acción:** Tres estados aparecen como nodos. Flechas con probabilidades salen de cada estado. Se arma una matriz por columnas; cada columna suma uno porque recoge los posibles destinos desde un estado de origen. El vector p se anima como barras que se redistribuyen.
- **Cámara y composición:** Plano fijo; diagrama de estados arriba y matriz P abajo; las barras de p se redistribuyen a la derecha.
- **Técnica candidata:** Manim 2D (diagrama de estados con flechas ponderadas y BarChart)
- **Qué debe inferirse:** La matriz de Markov actualiza distribuciones de probabilidad; sus columnas deben sumar uno con esta convención.
- **Fidelidad:** Convención de vectores columna, como en el Cuaderno 3 y en simulador_markov.html: cada columna suma uno. El Laboratorio 1 usa la convención por filas (p_{k+1}ᵀ=p_kᵀP, filas suman uno) y otra matriz; indicarlo en pantalla. El simulador también tiene tres estados, en otro orden (normal, mantenimiento, alerta) y con otras probabilidades: no identificar sus valores con este ejemplo.

### Escena 8 — ¿El sistema termina en una distribución estable?

- **Estado inicial:** La matriz P y las barras de p de la escena anterior.
- **Acción:** Las barras de probabilidad cambian durante varios pasos desde una distribución inicial asimétrica. Luego se aproximan a alturas fijas. Se muestra simultáneamente que las flechas entre estados siguen activas: estabilidad de distribución no equivale a inmovilidad de los individuos. Pausa de predicción de ~2 s tras «¿la distribución sigue cambiando para siempre o puede estabilizarse?».
- **Cámara y composición:** Plano fijo; las barras iteran durante unos pasos y se estabilizan mientras las flechas del diagrama siguen pulsando.
- **Técnica candidata:** Manim 2D (BarChart iterado y diagrama de estados animado)
- **Qué debe inferirse:** Un estado estacionario es una distribución invariante, no un estado físico donde nada cambia.
- **Fidelidad:** Conclusión de convergencia válida por la positividad de todas las entradas en esta matriz estocástica finita.

### Escena 9 — Tres trabajos distintos para una misma notación

- **Estado inicial:** Los tres objetos aparecen simultáneamente.
- **Acción:** Tres paneles se alinean: matriz de datos, sistema Ax=b y matriz de transición P. Una misma multiplicación se ilumina en los tres, pero cambian sus etiquetas, unidades y significado. El panel Markov queda listo para abrir el simulador. Un rótulo avisa: «Laboratorio 1: convención por filas, p_{k+1}ᵀ=p_kᵀP; las filas suman 1».
- **Cámara y composición:** Tríptico fijo de tres paneles; al final la cámara se acerca al panel de Markov.
- **Técnica candidata:** Manim 2D (tres paneles sincronizados y rótulo de convención)
- **Qué debe inferirse:** La notación común no elimina la semántica del modelo.
- **Fidelidad:** No transferir causalidad desde correlación ni identificar los valores del simulador o del Laboratorio 1 con la matriz P del ejemplo.
## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
