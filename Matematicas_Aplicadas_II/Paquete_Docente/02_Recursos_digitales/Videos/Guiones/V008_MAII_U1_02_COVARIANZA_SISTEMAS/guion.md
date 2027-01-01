# V008 — Datos, covarianza y sistemas lineales

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U1  
**ID curricular:** `VID-MAII-U1-02`  
**Resultado de aprendizaje:** RA2  
**Cuadernos:** Cuaderno 3 — Datos, covarianza y sistemas lineales  
**Laboratorio:** Laboratorio 1 — Temperatura de una placa disipadora  
**Entregas:** Entrega 2 — Datos, sistemas lineales y métodos de solución  
**Simuladores:** `simulador_sistemas_iterativos.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 930 palabras; 6,41 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede una misma notación matricial describir relaciones entre datos, expresar un balance y representar un fenómeno físico discretizado sin confundir esos significados?

## Propósito didáctico

Distinguir tres orígenes de las matrices: organizar datos, representar balances lineales y discretizar un fenómeno continuo; interpretar covarianza, correlación, residuos y estructura de banda.

## Escena 1 — Tres sensores, seis equipos, una pregunta

**Intención narrativa**

Establecer un conjunto de datos único y una pregunta persistente.

**Narración**

Seis equipos registran temperatura, vibración y consumo. A primera vista tenemos dieciocho números. Pero la pregunta importante no es cuánto mide cada sensor por separado: es si las variables se mueven juntas. Cuando una temperatura aumenta, ¿también suele aumentar la vibración? ¿Y el consumo? Para responder necesitamos organizar las observaciones, distinguir lo que cambia por la escala y lo que realmente indica una asociación.

**Dirección visual**

Aparece una tabla de seis equipos con tres columnas. La tabla se transforma en una matriz X: filas = equipos, columnas = variables. Cada columna conserva su etiqueta y unidad. Un recorrido visual sigue una fila y luego una columna para que no se confundan observaciones y variables. Pausa de predicción de ~2 s tras «¿Y el consumo?».

**Formulación y datos en pantalla**

X=[[62,2.1,120],[65,2.8,135],[58,1.9,110],[71,4.0,160],[68,3.2,150],[60,2.2,118]].

**Qué debe comprenderse**

Una matriz de datos organiza observaciones; no es automáticamente una transformación geométrica.

**Fidelidad**

Datos sintéticos de ejercicio, no mediciones reales de una empresa. Unidades: °C, mm/s y kWh, según el ejemplo del material.

## Escena 2 — Antes de comparar, centrar

**Intención narrativa**

Explicar el centrado como quitar el nivel medio de cada variable.

**Narración**

Las tres columnas viven en escalas muy distintas. Una temperatura ronda los sesenta grados; la vibración ronda dos o tres; el consumo está cerca de ciento treinta. Si queremos estudiar variación conjunta, primero separamos el nivel medio de cada variable. Restamos a cada observación la media de su columna. El resultado no dice que el equipo consuma cero o tenga temperatura cero: dice cuánto se aparta del promedio de esta muestra. Es importante distinguir trasladar una variable de cambiar sus unidades: restar una constante no altera la covarianza, pero multiplicar una columna por un factor sí cambia las covarianzas que la contienen.

**Dirección visual**

La tabla se desplaza a una gráfica de puntos por variable. Una línea horizontal marca la media de cada columna. Los puntos se trasladan verticalmente para mostrar desviaciones respecto de la media; las unidades originales permanecen indicadas. La matriz centrada aparece después de la operación, no antes.

**Formulación y datos en pantalla**

X_c=X−1μᵀ; μ=(64, 2.7, 132.1667).

**Qué debe comprenderse**

Centrar convierte valores absolutos en desviaciones comparables dentro de cada variable.

**Fidelidad**

Centrado por columna; no estandarizar todavía. La media muestral no es una constante física universal.

## Escena 3 — La covarianza pregunta si dos variables se acompañan

**Intención narrativa**

Construir la matriz de covarianza y explicar unidades.

**Narración**

Ahora multiplicamos, fila por fila, las desviaciones de dos columnas, las sumamos y dividimos entre ene menos uno: casi un promedio. Si suelen tener el mismo signo, la covarianza será positiva; si suelen tener signos opuestos, será negativa. En la diagonal aparece la varianza de cada variable. Fuera de ella aparecen las covarianzas. La matriz resume cómo varían juntas las columnas, pero sus números conservan las unidades de ambas variables multiplicadas. Por eso no conviene comparar directamente una covarianza entre temperatura y vibración con una covarianza entre temperatura y consumo.

**Dirección visual**

Se eligen dos columnas centradas. En cada fila se muestra el producto de desviaciones; productos positivos y negativos se suman y la suma se divide entre n−1. Luego se llena una matriz simétrica; la diagonal se diferencia visualmente de los términos cruzados.

**Formulación y datos en pantalla**

S=(X_cᵀX_c)/(n−1). S=[[24.4,3.84,96.6],[3.84,0.64,15.5],[96.6,15.5,388.1667]].

**Qué debe comprenderse**

La covarianza muestra dirección de asociación lineal en la muestra, pero depende de escala y unidades.

**Fidelidad**

Covarianza muestral con ddof=1. Las unidades de cada entrada son el producto de las unidades de sus dos variables.

## Escena 4 — Correlación: la misma asociación en una escala común

**Intención narrativa**

Normalizar covarianza y evitar inferencia causal.

**Narración**

Para comparar asociaciones en una escala común, dividimos cada covarianza por el producto de las desviaciones estándar. Así obtenemos la correlación, que está entre menos uno y uno. En estos datos, temperatura y vibración tienen una correlación cercana a cero coma noventa y siete, y temperatura y consumo una cercana a cero coma noventa y nueve. Son asociaciones lineales muy altas en esta pequeña muestra. Si cambiáramos grados Celsius por otra escala con un factor positivo, la covarianza cambiaría, pero la correlación se mantendría. Esa invariancia facilita comparar relaciones entre variables con escalas distintas. Aun así, seis filas no explican por qué ocurre la relación. Correlación no demuestra causalidad, y una muestra pequeña puede ocultar otros factores.

**Dirección visual**

Los mismos puntos se reescalan a una vista normalizada. Una nube ascendente se contrasta con el coeficiente r. Se resalta que las unidades desaparecen del valor de correlación, pero no aparece ninguna flecha causal entre variables.

**Formulación y datos en pantalla**

R_ij=S_ij/(s_i s_j). r(T,vib)=0.9717; r(T,consumo)=0.9926.

**Qué debe comprenderse**

La correlación facilita comparar fuerza y signo de asociaciones lineales; no identifica mecanismos causales.

**Fidelidad**

Valores reproducibles con la matriz sintética del Cuaderno 3. No inferir causalidad ni generalizar a población.

## Escena 5 — Otra matriz: un balance que debe cerrarse

**Intención narrativa**

Introducir sistemas lineales como otro papel matricial, enlazado por interpretación.

**Narración**

Una matriz también puede representar un sistema de balances. Imagina tres cantidades desconocidas que deben satisfacer tres ecuaciones simultáneamente. Ya no estamos describiendo cómo varían dos sensores, sino buscando un estado que cumpla todas las restricciones. La solución exacta del sistema sirve como referencia; en sistemas mayores, podemos construir aproximaciones iterativas y vigilar cuánto incumplen todavía las ecuaciones.

**Dirección visual**

La tabla de datos se pliega en una red de tres ecuaciones, con nodos x1,x2,x3. La matriz de coeficientes se muestra como conexiones del balance. Se resuelve el ejemplo pequeño y se deja claro que no es el mismo X de las mediciones.

**Formulación y datos en pantalla**

A=[[4,−1,0],[−1,4,−1],[0,−1,3]], b=(15,10,10)ᵀ, solución x=(5,5,5)ᵀ.

**Qué debe comprenderse**

La matriz de coeficientes codifica relaciones simultáneas y el vector solución debe satisfacerlas.

**Fidelidad**

Ejemplo algebraico de sistema lineal del material. No atribuir unidades físicas que no están definidas.

## Escena 6 — Aproximar una solución y medir el residuo

**Intención narrativa**

Mostrar Jacobi/Gauss–Seidel, convergencia y condicionamiento sin convertirlo en clase de algoritmos.

**Narración**

En vez de resolver todo de una vez, un método iterativo genera una sucesión de aproximaciones. En Jacobi cada componente nueva usa los valores de la iteración anterior; Gauss-Seidel aprovecha inmediatamente los valores recién calculados. Pero una lista de números que parece estabilizarse no basta. Sustituimos la aproximación en el sistema original y calculamos el residuo. Si el residuo es pequeño, las ecuaciones se satisfacen aproximadamente; la sensibilidad de la solución frente a perturbaciones depende además del condicionamiento. Un sistema mal condicionado puede amplificar una pequeña perturbación de los datos y desplazar bastante la solución, incluso cuando el residuo calculado sea pequeño. En nuestro ejemplo la dominancia diagonal estricta ofrece una condición suficiente útil para la convergencia de Jacobi; no es una regla universal para cualquier matriz.

**Dirección visual**

Se ve una iteración por fila. Jacobi actualiza simultáneamente; Gauss–Seidel actualiza en secuencia y reutiliza componentes nuevas. Al final, un vector de flechas residuales se reduce. Una barra indica ||Ax−b||, sin confundirla con el error verdadero de x.

**Formulación y datos en pantalla**

x^(k+1)=D⁻¹(b−(L+U)x^k) para Jacobi; r=b−Ax. Para el ejemplo, Jacobi desde 0: iteración 1=(3.75,2.5,3.3333); iteración 5≈(4.9734,4.9468,4.9646), ||r||₂≈0.1684.

**Qué debe comprenderse**

Los métodos iterativos aproximan; el residuo mide satisfacción del sistema, mientras condicionamiento mide sensibilidad.

**Fidelidad**

No presentar residuo pequeño como garantía universal de error pequeño si A está mal condicionada. La dominancia diagonal estricta del ejemplo da una condición suficiente útil para convergencia de Jacobi.

## Escena 7 — Cuando la matriz viene de un fenómeno: la aleta

**Intención narrativa**

Mostrar el tercer origen de las matrices: la discretización de un fenómeno continuo, que produce sistemas grandes con estructura.

**Narración**

Hay un tercer origen de las matrices, y en ingeniería es el más frecuente. Pensemos en una aleta de aluminio que sobresale de un motor caliente para entregar calor al aire. Su temperatura cambia a lo largo de la barra según una ecuación diferencial. Si dividimos la aleta en tramos cortos y reemplazamos la segunda derivada por una diferencia centrada, cada punto queda ligado solo a sus dos vecinos. Así aparece un sistema lineal con cientos o miles de incógnitas, pero casi vacío: su matriz solo tiene entradas en la diagonal principal y en las dos líneas contiguas. Se llama tridiagonal, y esa forma es información que vale la pena aprovechar.

**Dirección visual**

Una barra horizontal sale de una pared caliente; un degradado de color muestra la temperatura, que baja hacia la punta. La barra se divide en tramos con nodos. Se destaca un nodo y sus dos vecinos con arcos; al lado se arma fila a fila la matriz, y las entradas fuera de la banda aparecen como ceros atenuados. Pausa de ~2 s tras «cada punto queda ligado solo a sus dos vecinos».

**Formulación y datos en pantalla**

θ''=m²θ con m=10 m⁻¹, L=10 cm, θ(0)=80 K, θ'(L)=0; ecuación de cada nodo −θ_{i−1}+(2+m²h²)θ_i−θ_{i+1}=0; punta exacta θ(L)=80/cosh(1)≈51,84 K.

**Qué debe comprenderse**

Discretizar un fenómeno continuo produce sistemas grandes con estructura; cada fila expresa un balance local de energía.

**Fidelidad**

Aleta de aluminio del Cuaderno 3, §6: k=200 W/(m·K), h=25 W/(m²·K), diámetro 5 mm, punta aislada. La diferencia centrada tiene error de orden h²; no presentar la matriz como exacta respecto de la ecuación diferencial.

## Escena 8 — Aprovechar la estructura o pagar por ignorarla

**Intención narrativa**

Comparar métodos iterativos y eliminación por bandas en la aleta, con números que muestren por qué la estructura decide el método.

**Narración**

¿Conviene resolver la aleta con Jacobi, que solo necesita multiplicar por la matriz? Haz tu apuesta. Con cuarenta tramos, Jacobi necesita más de doce mil iteraciones para reducir el error un millón de veces, y Gauss-Seidel cerca de la mitad. La razón está en el radio espectral de la iteración, que se acerca a uno a medida que la malla se afina. En cambio, la eliminación gaussiana respeta la banda: no crea entradas nuevas fuera de ella y se reduce al algoritmo de Thomas, que hace unas ocho operaciones por incógnita. Para tres mil incógnitas, la matriz completa ocuparía setenta y dos megabytes y exigiría unos veinte mil millones de operaciones; las tres diagonales caben en setenta y dos kilobytes. Y con cuarenta tramos, la temperatura calculada en la punta queda a una milésima de grado de la exacta.

**Dirección visual**

Dos carriles. Arriba, contadores de iteraciones de Jacobi y Gauss–Seidel avanzan mientras una curva del error baja muy despacio en escala logarítmica. Abajo, el algoritmo de Thomas barre la banda hacia abajo (eliminación) y luego hacia arriba (sustitución) en dos pasadas. Al final, dos bloques de memoria comparan 72 MB con 72 kB. Pausa de ~2 s tras «Haz tu apuesta».

**Formulación y datos en pantalla**

ρ_J=2cos(π/(2n))/(2+(mh)²); con n=40, ρ_J≈0,99892 y ρ_GS=ρ_J²≈0,99783; iteraciones para reducir el error 10⁶ veces: 12 749 (Jacobi) y 6 375 (Gauss–Seidel). Thomas ≈8n operaciones; matriz completa ≈(2/3)n³; con n=3000, 72 MB frente a 72 kB. Error en la punta con n=40: 1,0×10⁻³ K.

**Qué debe comprenderse**

La estructura decide el método: los iterativos simples convergen despacio en mallas finas, y la eliminación por bandas es directa y barata.

**Fidelidad**

Número de iteraciones estimado con log(10⁻⁶)/log ρ, no contado en una corrida concreta. ρ_GS=ρ_J² vale para esta matriz tridiagonal. Los tiempos de cómputo dependen del equipo: no mostrar milisegundos como cifras absolutas.

## Escena 9 — Tres orígenes para una misma notación

**Intención narrativa**

Cerrar con la síntesis de los tres orígenes de una matriz y una pregunta de predicción para el simulador y el laboratorio.

**Narración**

Hemos visto matrices con tres orígenes. Una organiza observaciones y permite estudiar asociaciones. Otra expresa un balance pequeño que buscamos satisfacer. La tercera nace de discretizar un fenómeno físico y trae una estructura que decide cómo resolverla. La multiplicación se escribe igual en los tres casos; lo que cambia es el significado de los objetos y la manera sensata de trabajar con ellos. En el simulador de sistemas lineales puedes cambiar el número de tramos de la aleta y comparar métodos. Antes de moverlo, predice qué les pasa a las iteraciones de Jacobi si duplicas los tramos. En el Laboratorio uno llevarás la misma idea a una placa disipadora, donde la matriz ya no es tridiagonal, pero sigue casi vacía.

**Dirección visual**

Tres paneles se alinean: la matriz de datos X, el sistema Ax=b de 3×3 y el patrón tridiagonal de la aleta. Una misma multiplicación se ilumina en los tres, con etiquetas y unidades distintas. Al final la cámara se acerca al patrón de la aleta, que se transforma en el patrón de cinco diagonales de una placa. Rótulo: «Simulador de sistemas lineales · Laboratorio 1: placa disipadora».

**Formulación y datos en pantalla**

Datos: X; balance: Ax=b; aleta: Aθ=d tridiagonal. Iteraciones de Jacobi con 20 y 40 tramos: 3 186 y 12 749 (se multiplican por unas cuatro).

**Qué debe comprenderse**

La notación común no elimina la semántica del modelo, y la estructura de la matriz es parte del modelo.

**Fidelidad**

No transferir causalidad desde correlación. El simulador de sistemas lineales usa la misma aleta; la placa del Laboratorio 1 es bidimensional, su matriz tiene cinco diagonales no nulas y no se identifica con la de la aleta.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
