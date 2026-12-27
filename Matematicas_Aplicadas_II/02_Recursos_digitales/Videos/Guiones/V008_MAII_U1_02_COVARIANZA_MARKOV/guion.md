# V008 — Matrices que cuentan historias: covarianza, sistemas y cadenas de Markov

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U1  
**ID curricular:** `VID-MAII-U1-02`  
**Resultado de aprendizaje:** RA2  
**Cuadernos:** Cuaderno 03 — Datos, covarianza, sistemas lineales y cadenas de Markov  
**Laboratorio:** Laboratorio 1 — Estado operativo y mantenimiento preventivo (cadenas de Markov; convención por filas)  
**Entregas:** Entrega 2 — Sistemas iterativos y cadenas de Markov  
**Simuladores:** `simulador_markov.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 880 palabras; 6,07 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede una misma notación matricial describir relaciones entre datos, resolver un balance y modelar la evolución probabilística de un sistema sin confundir esos significados?

## Propósito didáctico

Distinguir tres papeles de las matrices: organizar datos, representar balances lineales y actualizar distribuciones de probabilidad; interpretar covarianza, correlación, residuos y estados estacionarios.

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

## Escena 7 — Una matriz de transición no es un sistema de balance

**Intención narrativa**

Introducir cadenas de Markov con estados y probabilidades.

**Narración**

Ahora imaginemos que cada equipo puede estar en tres estados: funcionamiento normal, alerta o mantenimiento. En cada periodo puede cambiar de estado con ciertas probabilidades. La matriz ya no contiene coeficientes de un balance ni observaciones de sensores: contiene probabilidades de transición. Si un vector de probabilidades describe la distribución actual entre estados, multiplicarlo por la matriz de transición produce la distribución del siguiente periodo. Aquí cada columna de la matriz suma uno. La hipótesis de Markov dice que, dentro del modelo, el próximo estado depende del estado actual, no de toda la historia anterior. Dicho de otro modo, conocer los estados previos no añade información una vez que conocemos el estado presente, según el supuesto del modelo. Esa es la propiedad de Markov: no significa que el sistema no tenga historia, sino que la historia queda resumida en el estado actual.

**Dirección visual**

Tres estados aparecen como nodos. Flechas con probabilidades salen de cada estado. Se arma una matriz por columnas; cada columna suma uno porque recoge los posibles destinos desde un estado de origen. El vector p se anima como barras que se redistribuyen.

**Formulación y datos en pantalla**

P=[[.82,.25,.15],[.10,.60,.20],[.08,.15,.65]], con filas y columnas en el orden normal, alerta, mantenimiento (estados A, B y C del Cuaderno 3); p_(k+1)=P p_k. Sumas de columnas =1.

**Qué debe comprenderse**

La matriz de Markov actualiza distribuciones de probabilidad; sus columnas deben sumar uno con esta convención.

**Fidelidad**

Convención de vectores columna, como en el Cuaderno 3 y en simulador_markov.html: cada columna suma uno. El Laboratorio 1 usa la convención por filas (p_{k+1}ᵀ=p_kᵀP, filas suman uno) y otra matriz; indicarlo en pantalla. El simulador también tiene tres estados, en otro orden (normal, mantenimiento, alerta) y con otras probabilidades: no identificar sus valores con este ejemplo.

## Escena 8 — ¿El sistema termina en una distribución estable?

**Intención narrativa**

Explicar estado estacionario y condiciones de convergencia.

**Narración**

Si repetimos la actualización, ¿la distribución sigue cambiando para siempre o puede estabilizarse? Buscamos un vector que no cambie al aplicar la matriz de transición: una distribución estacionaria. En este ejemplo todas las transiciones tienen probabilidad positiva. Para una cadena finita, esa positividad garantiza irreducibilidad y aperiodicidad; existe una única distribución estacionaria y las distribuciones iniciales convergen hacia ella. No significa que cada equipo deje de cambiar de estado: lo que se estabiliza es la distribución de probabilidades.

**Dirección visual**

Las barras de probabilidad cambian durante varios pasos desde una distribución inicial asimétrica. Luego se aproximan a alturas fijas. Se muestra simultáneamente que las flechas entre estados siguen activas: estabilidad de distribución no equivale a inmovilidad de los individuos. Pausa de predicción de ~2 s tras «¿la distribución sigue cambiando para siempre o puede estabilizarse?».

**Formulación y datos en pantalla**

p*=Pp*, p*≈(0.528846,0.245192,0.225962)ᵀ.

**Qué debe comprenderse**

Un estado estacionario es una distribución invariante, no un estado físico donde nada cambia.

**Fidelidad**

Conclusión de convergencia válida por la positividad de todas las entradas en esta matriz estocástica finita.

## Escena 9 — Tres trabajos distintos para una misma notación

**Intención narrativa**

Cerrar con síntesis y una pregunta de exploración del laboratorio.

**Narración**

Hemos usado matrices de tres maneras. Una organiza observaciones y permite estudiar asociaciones. Otra expresa un sistema de ecuaciones que buscamos satisfacer. La tercera transforma una distribución de probabilidades y describe su evolución. La multiplicación se parece en los tres casos; lo que cambia es el significado de los objetos. En el simulador de Markov y en el Laboratorio uno podrás explorar cadenas de tres estados; ojo, el laboratorio escribe las probabilidades por filas. Antes de mover los parámetros del simulador, predice si la distribución estacionaria cambia y distingue lo que ocurre con el individuo de lo que ocurre con la población.

**Dirección visual**

Tres paneles se alinean: matriz de datos, sistema Ax=b y matriz de transición P. Una misma multiplicación se ilumina en los tres, pero cambian sus etiquetas, unidades y significado. El panel Markov queda listo para abrir el simulador. Un rótulo avisa: «Laboratorio 1: convención por filas, p_{k+1}ᵀ=p_kᵀP; las filas suman 1».

**Formulación y datos en pantalla**

Datos: X; balance: Ax=b; Markov: p_(k+1)=Pp_k.

**Qué debe comprenderse**

La notación común no elimina la semántica del modelo.

**Fidelidad**

No transferir causalidad desde correlación ni identificar los valores del simulador o del Laboratorio 1 con la matriz P del ejemplo.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
