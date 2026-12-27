# V006 — Enfriamiento: una regla de cambio y su trayectoria

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U3  
**ID curricular:** `VID-MAI-U3-01`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 07 — Error, convergencia y estabilidad (estabilidad de Euler); Cuaderno 19 — Teorema fundamental del cálculo (separación de variables y Euler); Cuaderno 20 — Calibración de modelos separables  
**Laboratorio:** Laboratorio 3 — Acumulación, cuadratura y simulación de un proceso de enfriamiento  
**Entregas:** Entrega 6 — Cuadratura, calibración y problemas de valor inicial; Entrega 7 — Integración y modelos con condición inicial  
**Simuladores:** `simulador_edo_separable.html` (vaciado de un tanque con Euler y Heun)  
**Estado:** guion de trabajo v1.6; pendiente de aprobación editorial; sin voz ni animación producidas.  
**Locución estimada:** 1006 palabras; 6,94 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Si la temperatura de un objeto comienza a descender a una rapidez de 20.3 °C por unidad de tiempo, una extrapolación lineal de esa rapidez durante doce unidades llevaría a −163.6 °C, por debajo de un ambiente a 22 °C. La contradicción obliga a formular una ley donde la rapidez depende de la diferencia con el entorno. El episodio construye la EDO separable, su condición inicial y la solución exacta; después compara Euler, error relativo, orden y estabilidad, y termina con un caso sintético de ajuste y validación.

## Propósito didáctico

Que el estudiante formule y resuelva una ecuación diferencial separable con condición inicial, conserve la solución de equilibrio, compare Euler con la solución exacta mediante error relativo, orden y estabilidad, y distinga ajuste de validación en un caso sintético.

## Escena 1 — Si la rapidez no cambiara, el resultado sería absurdo

**Narración**

Imagina un objeto que empieza a ochenta grados Celsius dentro de un ambiente a veintidós. En ese instante, el modelo del laboratorio le asigna una rapidez inicial de enfriamiento de veinte coma tres grados por unidad de tiempo.

Hagamos una predicción extrema: ¿qué pasaría si esa rapidez permaneciera constante durante doce unidades? La extrapolación lineal daría menos ciento sesenta y tres coma seis grados. Un objeto que se enfría en un ambiente a veintidós no puede seguir perdiendo temperatura a la misma rapidez todo el tiempo.

Algo debe cambiar a medida que se enfría. ¿Qué variable controla ese cambio?

**Dirección visual**

Mostrar un termómetro esquemático en 80 °C y una referencia horizontal a 22 °C. La tangente inicial se prolonga como línea recta hasta t=12 y llega a −163.6 °C. Congelar el resultado con rótulo «extrapolación de rapidez inicial constante; no es una predicción física». Pregunta en pantalla antes de escribir la EDO.

**Formulación y datos en pantalla**

`T₀=80 °C`, `T_a=22 °C`, `T'(0)=−0.35(80−22)=−20.3 °C` por unidad de tiempo; extrapolación `80−20.3×12=−163.6 °C` con rótulo «extrapolación de rapidez inicial constante; no es una predicción física».

**Fidelidad**

Pendiente inicial `T'(0)=−0.35(80−22)=−20.3 °C` por unidad de tiempo. La extrapolación `80−20.3×12=−163.6 °C` es deliberadamente una hipótesis falsa de tasa constante, usada como contraste; no presentarla como solución del modelo.

## Escena 2 — La rapidez depende de la diferencia con el ambiente

**Narración**

La idea es que el objeto se enfría más deprisa cuando está mucho más caliente que el ambiente. A medida que la diferencia se reduce, también disminuye la rapidez de enfriamiento.

El modelo de Newton expresa esa relación: la derivada de la temperatura es menos k por la diferencia entre la temperatura del objeto y la temperatura ambiente. El signo negativo indica que, cuando el objeto está por encima del ambiente, su temperatura disminuye.

La rapidez ya no es constante. Cambia junto con el estado del objeto.

**Dirección visual**

Una barra representa `T−T_a` y controla la longitud de una flecha de cambio. Cuando la barra se acorta, la flecha también. Solo después aparece la ecuación.

**Formulación y datos en pantalla**

Barra `T−T_a` y flecha de cambio proporcional a ella.

$$
\frac{dT}{dt}=-k(T-T_a),\qquad k>0.
$$

**Fidelidad**

`k` tiene unidades inversas a la unidad temporal del modelo. No llamar minutos u horas al eje del Laboratorio 3.

## Escena 3 — La condición inicial selecciona una solución única

**Narración**

La ecuación describe cómo cambia la temperatura, pero todavía no determina una sola trayectoria. Necesitamos conocer el estado desde el que comienza el proceso.

En el Laboratorio tres, el ambiente está a veintidós grados y el objeto empieza a ochenta. Esa condición inicial selecciona la solución que atraviesa el punto correspondiente del plano tiempo-temperatura.

Como el lado derecho depende de la temperatura de forma afín, y por tanto Lipschitz, el teorema de existencia y unicidad garantiza una sola trayectoria para cada condición inicial. Cambiar la temperatura inicial produce otra solución de la misma ecuación.

**Dirección visual**

Construir un campo de pendientes en el plano tiempo-temperatura. Varias trayectorias posibles aparecen desde distintos puntos; iluminar solo la que pasa por `(0,80)`. La línea horizontal `T=T_a=22 °C` representa la solución de equilibrio.

**Formulación y datos en pantalla**

`T'=−k(T−T_a)`, `T(0)=80 °C`, `T_a=22 °C`, `k=0.35`; equilibrio `T=T_a=22 °C`; trayectoria iluminada por `(0,80)`.

**Fidelidad**

Problema inicial `T'=-k(T−T_a)`, `T(0)=80 °C`, `T_a=22 °C`, `k=0.35`. El lado derecho es afín en T y, por tanto, Lipschitz, por lo que el problema inicial tiene solución única.

## Escena 4 — Separar variables sin perder el equilibrio

**Narración**

Podemos resolver esta ecuación separando las variables. Pero hay un detalle: si dividimos por la diferencia entre la temperatura y la del ambiente, estamos suponiendo que esa diferencia no es cero.

Si el objeto empieza exactamente a la temperatura ambiente, no se enfría ni se calienta: permanece en equilibrio y la solución es constante. Para una condición inicial distinta del ambiente, sí podemos dividir, integrar y despejar.

Aparece una exponencial. La temperatura es el valor ambiente más la diferencia inicial multiplicada por un factor que disminuye con el tiempo. El objeto se acerca al ambiente de manera asintótica, sin alcanzarlo exactamente en un tiempo finito dentro de este modelo ideal.

**Dirección visual**

Mostrar primero la rama de equilibrio `T(t)=T_a`. Después, bifurcar a `T_0≠T_a`, separar `dT/(T−T_a)` y `−k dt`, integrar, aplicar la condición inicial y construir la curva exponencial.

**Formulación y datos en pantalla**

Rama de equilibrio `T(t)=T_a`; para `T₀≠T_a`, separación `dT/(T−T_a)=−k dt`.

$$
T(t)=T_a+(T_0-T_a)e^{-kt}.
$$

**Fidelidad**

No perder la solución de equilibrio al dividir. La solución exponencial no estacionaria requiere `T_0≠T_a`, con `k` y `T_a` constantes.

## Escena 5 — La solución exacta del caso de laboratorio

**Narración**

Sustituyamos los valores del laboratorio: ambiente de veintidós grados, temperatura inicial de ochenta y k igual a cero coma treinta y cinco por unidad de tiempo.

Después de doce unidades, el modelo predice aproximadamente veintidós coma ochenta y siete grados. La diferencia con el ambiente se ha reducido a menos de un grado. Por eso la curva cae con rapidez al principio y después se aplana: la propia ecuación explica la forma.

**Dirección visual**

Dibujar la solución exacta `T(t)=22+58e^(−0.35t)` y mover un marcador hasta `t=12`. Mostrar `T(12)≈22.869743 °C` y el exceso final `T(12)−T_a≈0.869743 °C`.

**Formulación y datos en pantalla**

`T(t)=22+58e^(−0.35t)`; `T(12)≈22.869743 °C`; exceso final `T(12)−T_a≈0.869743 °C`.

**Fidelidad**

No asignar unidad física al tiempo. Resultado analítico del Laboratorio 3.

## Escena 6 — Euler: caminar sobre el campo de pendientes

**Narración**

Si no tuviéramos una fórmula exacta, Euler aproximaría la trayectoria con pasos: en cada punto usa la pendiente actual como si se mantuviera constante durante el siguiente intervalo.

Piensa en h como la longitud de una zancada sobre el campo. Con h igual a dos, el error final es de unos cero coma ochenta y tres grados. Parece pequeño frente a la caída inicial de cincuenta y ocho, pero al final el exceso sobre el ambiente es solo cero coma ochenta y siete grados: el error representa el noventa y cinco por ciento de ese exceso. Con h igual a cero coma veinticinco, baja a unos cero coma quince grados. La referencia con la que comparamos el error importa.

Hay una conexión con el episodio de integrales: si la tasa depende solo del tiempo, Euler acumula rectángulos por la izquierda. Aquí la tasa depende también de la temperatura calculada, así que la pendiente se actualiza en cada paso. Es una conexión, no el mismo problema.

**Dirección visual**

La trayectoria exacta y las poligonales de Euler comparten el campo de pendientes. El paso h controla la longitud de cada segmento. Mostrar tabla de errores absolutos y una barra de referencia del exceso final 0.8697 °C. La barra relativa revela que el error de h=2 ocupa ≈95% del exceso restante.

**Formulación y datos en pantalla**

Pasos `h=2, 1, 0.5, 0.25`; barra de referencia del exceso final `0.8697 °C`.

| h | Error absoluto final | Error / exceso final |
|---:|---:|---:|
| 2 | 0.82746 °C | 95 % |
| 1 | 0.53984 °C | 62 % |
| 0.5 | 0.29652 °C | 34 % |
| 0.25 | 0.15425 °C | 18 % |

**Fidelidad**

El error absoluto se compara con la solución exacta a `t=12`; el exceso exacto final es `T(12)−T_a≈0.869743 °C`. No decir que 0.83 °C es despreciable por ser pequeño frente a 58 °C. Euler explícito es un método global de primer orden.

## Escena 7 — Reducir el paso revela el orden del método

**Narración**

Hay otra forma de leer la tabla. Cada vez que dividimos el paso por dos, el error se reduce en una proporción que se acerca cada vez más a la mitad. Las razones observadas pasan de uno coma cincuenta y tres a uno coma ochenta y dos y luego a uno coma noventa y dos, acercándose a dos.

Ese patrón es coherente con el orden global uno del método de Euler explícito: en el régimen de convergencia, el error global es aproximadamente proporcional al tamaño del paso cuando este es pequeño. No significa que cualquier problema se comporte igual con cualquier paso, pero sí nos da una expectativa cuantitativa para este método y este caso.

**Dirección visual**

Construir un gráfico log-log de error frente a h y revelar una pendiente de referencia uno. Después, cambiar al factor `1−hk` que gobierna el exceso de temperatura en la recurrencia de Euler.

**Formulación y datos en pantalla**

Gráfico log-log de error frente a `h` con pendiente de referencia 1; cocientes `0.827461/0.539839≈1.53`, `0.539839/0.296522≈1.82`, `0.296522/0.154250≈1.92`.

**Fidelidad**

Razones de errores `0.827461/0.539839≈1.53`, `0.539839/0.296522≈1.82`, `0.296522/0.154250≈1.92`; tienden a 2 al reducir h a la mitad. Presentarlo como evidencia de orden uno en este experimento, no como identidad exacta para todos los pasos.

## Escena 8 — Precisión y estabilidad no son lo mismo

**Narración**

Para esta ecuación, Euler multiplica en cada paso el exceso de temperatura por uno menos h por k. Si ese factor queda entre cero y uno, el exceso disminuye sin cambiar de signo. Si es negativo, la aproximación cruza el ambiente en cada paso y alterna de lado. Si su valor absoluto supera uno, la amplitud crece y el método se vuelve inestable.

Los cuatro pasos del laboratorio están en el régimen monótono. Los otros regímenes son pruebas diagnósticas: muestran lo que podría ocurrir si el paso fuera demasiado grande. No describen un objeto que realmente oscila alrededor de la temperatura ambiente; describen el comportamiento del algoritmo.

**Dirección visual**

Sobre una recta del exceso `T_n−T_a`, aplicar el factor `1−hk`: contracción positiva, multiplicación negativa con amplitud decreciente y amplificación. Un panel separado mantiene los valores del laboratorio; otro muestra los casos diagnósticos.

**Formulación y datos en pantalla**

`T_(n+1)−T_a=(1−hk)(T_n−T_a)`; estable si `0<hk<2`; monótono si `0<hk≤1`; laboratorio `hk=0.7, 0.35, 0.175, 0.0875`.

**Fidelidad**

Estabilidad lineal de Euler para esta ecuación: `0<hk<2`; acercamiento monótono desde arriba para `0<hk≤1`. En el laboratorio, `hk={0.7,0.35,0.175,0.0875}`, todos entre cero y uno.

## Escena 9 — Ajustar parámetros no es conocerlos

**Narración**

En una aplicación, quizá no conozcamos la temperatura inicial, la rapidez de enfriamiento ni la temperatura ambiente. Podemos estimarlos a partir de observaciones y reservar algunos datos para probar cómo predice el modelo.

El Cuaderno veinte utiliza ocho observaciones sintéticas: cinco para ajustar tres parámetros y tres para validar en tiempos posteriores. El ajuste devuelve una temperatura ambiente cercana a veinte coma cuatro grados, aunque los datos se generaron con veintidós. No es un error del guion: muestra que con pocos datos y parámetros que se compensan, una estimación puede diferir del valor utilizado para generar la serie.

La raíz del error cuadrático medio es de unos cero coma veintiún grados en los datos de ajuste; en los tres puntos reservados sube a uno coma treinta y tres. Los residuos posteriores son pequeños al principio y después alcanzan cerca de menos un grado y menos dos grados. Es una pequeña prueba temporal, no una validación experimental robusta.

**Dirección visual**

Mostrar los ocho puntos sintéticos; cinco aparecen como entrenamiento y tres quedan fuera del ajuste. Revelar la curva y, al final, los residuos de validación para t=5,6,7 (aproximadamente +0.05, −0.95 y −2.10 °C). Los parámetros se muestran redondeados (`T0≈85 °C`, `k≈0.313`, `T_a≈20.4 °C`), no con seis decimales. Añadir nota «datos sintéticos; 5 puntos de ajuste / 3 de validación temporal».

**Formulación y datos en pantalla**

Ocho datos sintéticos: 5 de ajuste y 3 de validación temporal (`t=5,6,7`). Estimados redondeados: `T0≈85 °C`, `k≈0.313`, `T_a≈20.4 °C`. RMSE de ajuste ≈0.21 °C; de validación ≈1.33 °C. Residuos (predicción − observación) ≈+0.05, −0.95 y −2.10 °C.

**Fidelidad**

El notebook genera datos con `T_a=22`, `T_0=85`, `k=0.32`, ruido normal σ=0.8 y semilla 7. El ajuste de los cinco primeros puntos obtiene aproximadamente `T0=85.0984`, `k=0.312665`, `T_a=20.4282`; RMSE de entrenamiento `0.2132 °C`, validación `1.3325 °C`. La correlación estimada entre k y T_a es alta (~0.981) y el número de observaciones es pequeño. Los últimos tres puntos constituyen extrapolación temporal respecto al intervalo de ajuste. No narrar parámetros con falsa precisión ni confundir los valores generadores con los estimados.

Residuo = predicción − observación (convención del Cuaderno 20, `return pred-datos`).

## Notas de fidelidad y límites

### Cierre editorial

El gancho es una extrapolación deliberadamente absurda de la pendiente inicial, no una predicción física. La escena de Euler compara error absoluto y error relativo al exceso restante; el orden uno se muestra con los cocientes de error. La validación del Cuaderno 20 se identifica como sintética, pequeña y temporalmente extrapolada. No producir voz, animación o timestamps en esta fase.

### Ubicación curricular

El catálogo ubica el episodio en la Unidad 3 con el ID `VID-MAI-U3-01`; el mapa general de Manim menciona también la solución numérica de EDO en la Unidad 2. Se conservan la unidad y el ID.

### Guía de pronunciación

Lipschitz: «líp-shits».

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra de la locución real; las retenciones de `hold_or_read_time` se suman en el montaje.
