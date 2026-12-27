# V022 — Dos pendientes no son lo mismo que una buena predicción

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U1  
**ID curricular:** `VID-MAIV-U1-02`  
**Resultado de aprendizaje:** RA2  
**Cuadernos:** Cuaderno 05 (Heun, RK4, orden, error, control adaptativo y eventos)  
**Laboratorio:** Laboratorio 1 — EDO y métodos numéricos de orden superior  
**Entregas:** Entrega 2 — Heun, RK4, error y convergencia; Entrega 4 — Retratos de fase, Euler vectorial y eventos (eventos); Entrega 1 — EDO lineales de primer orden y modelación (comparación Euler y RK4)  
**Simuladores:** `simulador_heun_rk4.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 668 palabras; 4,61 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cuánta información local necesita un método numérico para seguir una trayectoria y cómo sabemos si el paso elegido es suficiente?

## Propósito didáctico

Explicar el mecanismo de Heun y RK4, distinguir error local y global, mostrar el orden de convergencia mediante refinamiento del paso y explicar criterios de selección y adaptación del paso sin reenseñar Euler escalar.

## Escena 1 — Una trayectoria exacta como referencia

**Narración**

Tomemos una variable que decae según una ley proporcional a su estado: ye prima es menos diez por ye, y comienza en uno. En medio segundo, la solución exacta vale e a la menos cinco: aproximadamente cero coma cero cero seis siete cuatro. La computadora no avanza de manera continua; construye la trayectoria paso a paso. La pregunta es cuánto puede desviarse sin que esa aproximación deje de ser útil.

**Dirección visual**

Un punto parte de y=1 y sigue la curva exponencial hasta t=0.5. Congelar el valor exacto al final y mostrar una regla temporal con solo cinco pasos de h=0.1. No introducir método todavía. Pregunta en pantalla: «¿qué ocurre si solo miramos la pendiente al comienzo de cada paso?»

**Formulación y datos en pantalla**

`y′=−10y, y(0)=1, 0≤t≤0.5; y(0.5)=e⁻⁵≈0.006737947.`

**Qué debe comprenderse**

El método numérico construye una trayectoria a partir de información local en pasos finitos.

**Fidelidad**

Problema de referencia del Cuaderno 05 (celda -011). La narración redondea a cuatro cifras significativas (0,006 74), igual que en la Escena 4.

## Escena 2 — Heun mira el comienzo y el final previsto

**Narración**

Euler, que ya conoces, utiliza la pendiente al comienzo del paso. Heun mejora esa idea: primero hace una predicción con esa pendiente; después evalúa la pendiente en el extremo predicho y promedia las dos. La primera pendiente estima cómo empieza el cambio; la segunda corrige la dirección usando el estado al que acabamos de llegar. La actualización no es una media arbitraria: es la regla del trapecio aplicada a la integral de la pendiente, usando el extremo que predijo Euler.

**Dirección visual**

Dibujar un paso h desde (t_n,y_n). La pendiente k1 genera un punto predictor al final; allí aparece k2. Trazar la recta de predicción y después el segmento corregido con la pendiente promedio. Escribir las fórmulas en dos capas, primero el predictor y luego el corrector; sombrear el trapecio bajo las dos pendientes para ilustrar la regla del trapecio.

**Formulación y datos en pantalla**

`k1=f(tn,yn); y*=yn+h k1; k2=f(tn+h,y*); yn+1=yn+h(k1+k2)/2.`

**Qué debe comprenderse**

Heun utiliza dos evaluaciones de la pendiente y una corrección basada en su promedio.

**Fidelidad**

Heun es un método de orden dos con dos evaluaciones de f por paso; la analogía con el trapecio se refiere a la integral de la pendiente sobre el paso, con el extremo estimado por Euler.

## Escena 3 — RK4 toma cuatro muestras dentro del mismo paso

**Narración**

El método de Runge-Kutta de cuarto orden, que abreviaremos erre ka cuatro, utiliza cuatro pendientes: al inicio, dos estimaciones en el punto medio y una al final. No las promedia por igual. Combina la primera y la última con peso uno, y las dos centrales con peso dos. La ponderación permite que la información del interior del paso influya en la actualización. Cuatro evaluaciones no significan cuatro veces mejor en cualquier problema; significan un método con una estructura de aproximación distinta.

**Dirección visual**

El paso se representa como un arco de trayectoria. Cuatro marcadores se colocan en el inicio, dos veces en el punto medio (con estados intermedios distintos) y al final. Cada vector de pendiente tiene un peso visual (1, 2, 2, 1). La combinación ponderada produce un único desplazamiento final; no dibujar cuatro trayectorias independientes.

**Formulación y datos en pantalla**

`k1,k2,k3,k4; yn+1=yn+h(k1+2k2+2k3+k4)/6.`

**Qué debe comprenderse**

RK4 combina cuatro pendientes ponderadas para obtener una aproximación de orden global cuatro en problemas suaves.

**Fidelidad**

RK4 usa cuatro evaluaciones de f por paso, el doble que Heun; el orden cuatro exige suficiente suavidad de la solución. La sigla se pronuncia «erre ka cuatro» en todo el episodio.

## Escena 4 — En el mismo problema, los errores son distintos

**Narración**

Con cinco pasos en medio segundo, Heun termina exactamente en un treinta y dosavo, unas cuatro coma seis veces el valor exacto. Erre ka cuatro termina en cero coma cero cero siete cuatro, frente a cero coma cero cero seis siete cuatro de la referencia: un error cercano al diez por ciento. Heun conserva la tendencia, pero queda más lejos; erre ka cuatro ya está mucho más cerca. No basta decir que erre ka cuatro es mejor: debemos comprobar qué ocurre cuando cambiamos el paso y cuánto cuesta obtener esa mejora.

**Dirección visual**

Mostrar tres curvas en la misma escala y un acercamiento al extremo final. Anotar solo los valores finales, con igual número de cifras significativas. El punto de RK4 queda junto a la referencia; Heun queda visible por encima. Mantener la misma h=0.1 y n=5 para ambos. Mostrar el factor por paso: Heun multiplica por 0.5 y RK4 por 0.375 en cada paso (z=hλ=−1).

**Formulación y datos en pantalla**

`n=5, h=0.1; Heun=0.03125=1/32=0.5⁵; RK4≈0.007416=0.375⁵; exacta≈0.006738; Heun/exacta≈4.64; error relativo RK4≈10 %.`

**Qué debe comprenderse**

La comparación justa usa la misma ecuación, intervalo, condición inicial y paso.

**Fidelidad**

Cifras de la verificación (Cuaderno 05, celda -011). En el simulador el intervalo es fijo [0,3]; el mismo factor por paso se reproduce con k=2 y n=6 (z=hk=1), no con los valores del video.

## Escena 5 — Reducir el paso revela el orden

**Narración**

Ahora duplicamos el número de pasos y volvemos a hacerlo. Para Heun, al reducir el paso a la mitad, el error global tiende a reducirse aproximadamente por cuatro. Para erre ka cuatro, tiende a reducirse por dieciséis. Esa es la huella de sus órdenes: dos y cuatro. En el experimento concreto, los cocientes se acercan a esos factores a medida que refinamos la malla. Al principio pueden desviarse porque aún no estamos en el régimen asintótico.

**Dirección visual**

Animar las mallas n=5, 10, 20, 40, 80; debajo, dos curvas log-log de error frente a h. Superponer pendientes guía de 2 y 4, sin afirmar que las primeras muestras deban caer exactamente sobre la recta. Mostrar la tabla abreviada de errores finales por n y los cocientes al duplicar n.

**Formulación y datos en pantalla**

`Heun errores: 0.0245121, 0.0023570, 0.0004367, 0.00009706, 0.00002303; RK4: 6.778e−4, 2.673e−5, 1.352e−6, 7.608e−8, 4.513e−9 para n=5,10,20,40,80. Cocientes Heun: 10.40, 5.40, 4.50, 4.22; RK4: 25.36, 19.77, 17.77, 16.86.`

**Qué debe comprenderse**

El orden global se observa en la tasa con que disminuye el error al refinar el paso.

**Fidelidad**

Los cocientes solo se acercan a 4 y 16 en el régimen asintótico; con n=5 los factores observados son 10.40 y 25.36. No presentar las primeras muestras como prueba del orden.

## Escena 6 — Error local y global no son la misma cantidad

**Narración**

El error local pregunta qué tan lejos queda un paso si comenzamos desde el valor exacto. El error global acumula los efectos de todos los pasos anteriores. Por eso el error local de Heun es del orden de hache al cubo, pero el global es del orden de hache al cuadrado: al acumular del orden de uno sobre hache pasos se pierde una potencia. Para erre ka cuatro son hache a la quinta y hache a la cuarta, respectivamente. El error no se controla solo mirando el último punto: hay que estudiar la trayectoria, la regularidad de la solución y el rango de pasos usado.

**Dirección visual**

Una sola etapa exacta se separa del recorrido acumulado. En el panel superior, un error local por paso; en el inferior, la suma de errores que llega al punto final. Etiquetar O(h³) local y O(h²) global para Heun, y O(h⁵) y O(h⁴) para RK4. Mostrar el conteo de pasos 1/h que explica la pérdida de una potencia. No presentarlo como igualdad exacta de constantes.

**Formulación y datos en pantalla**

`Heun: error local O(h³), global O(h²); RK4: local O(h⁵), global O(h⁴); número de pasos ∝ 1/h; bajo suavidad.`

**Qué debe comprenderse**

La acumulación de errores explica la diferencia entre el orden del error local y el del error global.

**Fidelidad**

El orden de un método es el de su error global (dos para Heun, cuatro para RK4); lo que es O(h³) u O(h⁵) es el error local de truncamiento. No llamar «orden tres» a Heun.

## Escena 7 — A veces conviene dejar que el método elija el paso

**Narración**

Un paso muy pequeño puede ser costoso; uno muy grande puede perder cambios importantes. Los integradores adaptativos estiman el error local y ajustan el tamaño del paso según tolerancias relativas y absolutas. Los eventos permiten detener la integración cuando ocurre una condición, por ejemplo, cuando una variable cruza cierto umbral. Las tolerancias guían el control numérico; no son una garantía universal del error global de la solución.

**Dirección visual**

Mostrar una malla densa en una zona de cambio rápido y una malla más abierta donde la curva es suave, con el ejemplo del Cuaderno 05 (y′=−2y+sin 3t, y(0)=1). Aparece un evento como línea horizontal y=0.5 y el punto donde la trayectoria lo cruza (t≈0.855). Panel lateral con rtol=1e−7 y atol=1e−9; no presentar esos valores como error global certificado.

**Formulación y datos en pantalla**

`Cuaderno 05: solve_ivp con rtol=1e−7, atol=1e−9 y evento y=0.5 (t≈0.855, celda -008); Entrega 4 para eventos; no prometer cota global automática.`

**Qué debe comprenderse**

El control adaptativo distribuye el esfuerzo de cómputo donde el estimador local lo necesita.

**Fidelidad**

El evento y las tolerancias provienen del Cuaderno 05; la Entrega 2 no usa solve_ivp ni eventos, que aparecen en la Entrega 4. rtol y atol controlan el error local estimado, no el global.

## Escena 8 — Elegir un método es justificar una decisión

**Narración**

En el Cuaderno cinco y en la Entrega dos compararás métodos con una misma ecuación y observarás cómo cambia el error al refinar el paso. En el Laboratorio uno medirás el orden de cada método en la caída de un paracaidista y verás qué ocurre cuando un paso cruza la apertura del paracaídas. La decisión no se reduce a escoger el método con más etapas: importa la precisión requerida, el costo de evaluar la función, la suavidad de la solución y si el proceso tiene eventos o escalas rápidas. La gráfica de convergencia convierte esa elección en evidencia.

**Dirección visual**

Volver a las dos curvas del comienzo. Presentar una ficha de decisión con precisión, costo (evaluaciones de f: Heun 2 por paso, RK4 4 por paso), regularidad y eventos. Mostrar brevemente el simulador de Heun y RK4 con k=2 y n=6. Cerrar sobre una trayectoria y la pregunta: «¿qué evidencia te haría reducir el paso?»

**Formulación y datos en pantalla**

`RA2; Cuaderno 05; Entrega 2 (y′=t−y, h=0.2, 0.1, 0.05; tolerancia 10⁻⁵); simulador_heun_rk4.html con k=2, n=6.`

**Qué debe comprenderse**

La selección del integrador debe justificarse por error, costo y características del problema.

**Fidelidad**

El Laboratorio 1 mide órdenes observados en el paracaidista (Euler 1.00, Heun 2.05, RK4 4.05), no en el problema del video; la comparación se hace en el Cuaderno 05 y en la Entrega 2, cuyo problema es y′=t−y, no el del video. El simulador resuelve y′=−ky en [0,3].

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. Todas las cifras del problema y′=−10y proceden del Cuaderno 05 y se reproducen en la verificación.

### Materiales y simuladores

El cierre remite al Cuaderno 05, a la Entrega 2 y al Laboratorio 1 (paracaidista con apertura, órdenes observados y eventos). `simulador_heun_rk4.html` resuelve y′=−ky, y(0)=1 en [0,3] con k entre 0.2 y 4 y n entre 1 y 120; no admite el intervalo [0,0.5] ni k=10. El caso equivalente del video (z=hk=1 por paso) se obtiene con k=2 y n=6.

### Notas de locución

«RK4» se escribe y se pronuncia «erre ka cuatro» tras la primera mención completa del método de Runge-Kutta de cuarto orden. «Hache» es el tamaño de paso.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 70 | 29 | 0:00 |
| 2 | 80 | 33 | 0:29 |
| 3 | 81 | 34 | 1:02 |
| 4 | 91 | 38 | 1:36 |
| 5 | 76 | 31 | 2:13 |
| 6 | 105 | 43 | 2:45 |
| 7 | 67 | 28 | 3:28 |
| 8 | 70 | 29 | 3:56 |
| Total | 640 | 265 | |
