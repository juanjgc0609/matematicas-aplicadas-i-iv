# V010 — El cambio visto de cerca: parciales, gradiente, Jacobiano y Hessiano

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U2  
**ID curricular:** `VID-MAII-U2-01`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 5 — Diferenciabilidad, derivadas parciales, gradiente y plano tangente; Cuaderno 6 — Regla de la cadena, Jacobiano y Hessiano; Cuaderno 8 — Newton multivariable y optimización numérica (solo Newton para sistemas)  
**Laboratorio:** Laboratorio 2 — Ajuste de caudal y temperatura de un proceso  
**Entregas:** Entrega 4 — Derivadas parciales, diferencial y gradiente; Entrega 5 — Regla de la cadena, optimización multivariable y método de Newton  
**Simuladores:** `simulador_gradiente_superficies.html`; `simulador_jacobiano_hessiano.html`; `simulador_newton_multivariable.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 846 palabras; 5,83 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo aproximamos el efecto de un pequeño cambio en varias entradas sin recalcular desde cero todo el sistema?

## Propósito didáctico

Comprender el cambio local de funciones escalares y vectoriales mediante derivadas parciales, diferenciabilidad, plano tangente, gradiente, Jacobiano, regla de la cadena, Hessiano y propagación lineal de incertidumbre.

## Escena 1 — Una pequeña variación puede cambiar la salida

**Intención narrativa**

Retomar la lectura de superficies de V009 con una nueva superficie, f=x²+2y², y plantear una pregunta de cambio local.

**Narración**

En el video anterior aprendimos a leer una superficie. Ahora supongamos que estamos en un punto y movemos un poco las entradas. ¿Cuánto cambia la salida? Si cambiamos solo la entrada equis, obtenemos una tasa; si cambiamos solo la entrada ye, obtenemos otra. Pero en una aplicación real ambas entradas pueden variar al mismo tiempo. Necesitamos una regla que reúna esos cambios y nos permita predecir la respuesta cerca del punto.

**Dirección visual**

Se recupera una superficie suave con un punto marcado. Primero se mueve solo en x, luego solo en y, y finalmente en una dirección diagonal. Las pequeñas variaciones se dibujan como desplazamientos sobre el plano y cambios verticales sobre la superficie.

**Formulación y datos en pantalla**

Δz≈? con Δx y Δy pequeños.

**Qué debe comprenderse**

La pregunta cambia de qué valores toma la función a cuánto cambia cerca de una entrada.

**Fidelidad**

Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.

## Escena 2 — Las derivadas parciales son cortes de la misma superficie

**Intención narrativa**

Explicar derivadas parciales manteniendo fija la otra entrada.

**Narración**

Para medir el cambio respecto a equis, congelamos ye y recorremos una sección de la superficie. Para medirlo respecto a ye, congelamos equis. Son dos cortes de la misma función. En el ejemplo, equis al cuadrado más dos ye al cuadrado, en el punto uno, uno, la salida vale tres; la pendiente del corte en equis es dos y la del corte en ye es cuatro. No son dos funciones desconectadas: son las respuestas locales de una misma superficie ante dos movimientos coordinados.

**Dirección visual**

La superficie se ilumina en el punto (1,1). Una cortina vertical recorre la sección y=1 para mostrar ∂f/∂x; después otra fija x=1 para mostrar ∂f/∂y. Se comparan las pendientes en los dos cortes, manteniendo una escala compatible.

**Formulación y datos en pantalla**

f=x²+2y²; f(1,1)=3; f_x=2x→2; f_y=4y→4 en (1,1).

**Qué debe comprenderse**

Cada parcial mide cambio en una dirección coordenada, con las demás entradas fijas.

**Fidelidad**

Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.

## Escena 3 — El plano tangente reúne los dos cambios

**Intención narrativa**

Introducir diferenciabilidad y aproximación lineal mediante un plano que toca localmente.

**Narración**

Si la superficie es suficientemente regular, las dos tasas se combinan en un plano tangente. Cerca del punto, ese plano funciona como una aproximación local: predice la salida sumando los cambios aportados por equis y por ye. En nuestro ejemplo, el plano pasa por el punto uno, uno, tres y tiene pendientes dos y cuatro. Cuanto más cerca del punto nos quedemos, mejor suele representar a la superficie; lejos de él, la curvatura puede hacer que la aproximación pierda precisión.

**Dirección visual**

Un plano tangente se construye en (1,1,3). La cámara se acerca al contacto: a gran escala el plano y la superficie se separan; en zoom local parecen coincidir. Se muestra un desplazamiento pequeño desde el punto y se comparan alturas exacta y aproximada.

**Formulación y datos en pantalla**

z≈3+2(x−1)+4(y−1)=2x+4y−3.

**Qué debe comprenderse**

El plano tangente es una sola regla lineal que combina variaciones en varias direcciones.

**Fidelidad**

La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.

## Escena 4 — El gradiente responde dónde crece más rápido

**Intención narrativa**

Construir el gradiente como vector normal a curvas de nivel y dirección de máximo crecimiento.

**Narración**

Las derivadas parciales pueden reunirse en un vector: el gradiente. En un punto, apunta hacia la dirección de máximo crecimiento local. Su longitud indica la tasa máxima por unidad de distancia. Si queremos disminuir la función con mayor rapidez local, usamos la dirección contraria. Y si nos movemos a lo largo de una curva de nivel, el cambio de primer orden es cero: por eso el gradiente es perpendicular a esa curva cuando no es nulo.

**Dirección visual**

La vista cambia a curvas de nivel. Una flecha de gradiente emerge perpendicular al contorno; otra flecha opuesta apunta hacia descenso. Se comparan varias direcciones unitarias y se resalta la que tiene mayor producto con el gradiente.

**Formulación y datos en pantalla**

∇f=(f_x,f_y); D_uf=∇f·u. En (1,1), ∇f=(2,4); para u=(3/5,4/5), D_uf=4.4; ||∇f||=2√5.

**Qué debe comprenderse**

El gradiente conecta geometría de contornos y tasa de cambio.

**Fidelidad**

u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.

## Escena 5 — Tener parciales no basta para tener un buen plano

**Intención narrativa**

Distinguir existencia de parciales y diferenciabilidad.

**Narración**

Hay una precaución. Que existan las dos derivadas parciales en un punto no garantiza, por sí solo, que la función tenga un único plano que la aproxime bien desde todas las direcciones. Mira esta superficie: sus dos cortes coordenados por el origen son planos, pero sobre la diagonal forma un pliegue que ningún plano aproxima bien. La diferenciabilidad exige un modelo lineal común cuyo error sea pequeño comparado con la distancia al punto. Una condición práctica suficiente es que las parciales sean continuas en una vecindad. No es la única forma de demostrarlo, pero evita confundir dos cortes correctos con una superficie bien aproximada en conjunto.

**Dirección visual**

Se muestra f(x,y)=xy/√(x²+y²), con f(0,0)=0: los dos cortes coordenados son rectas horizontales (pendiente 0), pero sobre la diagonal y=x la superficie forma un pliegue en V de altura |x|/√2 y el plano z=0 no la aproxima. Luego se muestra una superficie suave con plano tangente común. No usar una animación que sugiera que basta con evaluar dos cortes.

**Formulación y datos en pantalla**

f(a+h)=f(a)+∇f(a)·h+o(||h||). Contraejemplo: f=xy/√(x²+y²), f(0,0)=0; f_x(0,0)=f_y(0,0)=0, pero |f(t,t)−0|/‖(t,t)‖=1/2 ↛ 0.

**Qué debe comprenderse**

Diferenciabilidad controla el error en todas las direcciones simultáneamente.

**Fidelidad**

La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.

## Escena 6 — Cuando la salida tiene varias componentes, aparece el Jacobiano

**Intención narrativa**

Extender la aproximación local a aplicaciones vectoriales.

**Narración**

Hasta ahora una entrada con dos componentes producía un número. Pero un sistema puede transformar dos entradas en dos salidas: una nueva posición, dos mediciones o dos características calculadas. La derivada ya no es un vector, sino una matriz. Cada fila registra cómo cambia una salida respecto de todas las entradas. Esa matriz es el Jacobiano: la mejor transformación lineal local de la aplicación.

**Dirección visual**

Dos controles de entrada mueven un punto en el plano; dos salidas aparecen en otro panel. Se colorea la influencia de cada entrada en cada salida y se forma una matriz 2×2. Un pequeño vecindario alrededor del punto se compara con su imagen aproximada por el Jacobiano.

**Formulación y datos en pantalla**

F(x₁,x₂)=(x₁²+e^{x₂}, x₁x₂+sin x₁); J_F=[[2x₁,e^{x₂}],[x₂+cos x₁,x₁]].

**Qué debe comprenderse**

El Jacobiano es la matriz de sensibilidad local de una aplicación vectorial.

**Fidelidad**

El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.

## Escena 7 — Las derivadas también se encadenan

**Intención narrativa**

Explicar la regla de la cadena como composición de transformaciones locales.

**Narración**

En un proceso de varias etapas, una salida intermedia alimenta a otra función. Para saber cómo una entrada inicial afecta al resultado final, no basta con mirar una sola etapa. Multiplicamos las matrices de sensibilidad de cada etapa: la de la última etapa a la izquierda y la de la primera a la derecha. Es la regla de la cadena en forma matricial. Esta misma estructura permite calcular cómo se propaga el cambio a través de redes de operaciones y es la base matemática de la retropropagación en aprendizaje automático.

**Dirección visual**

Una entrada x genera dos variables intermedias u=x² y v=e^x; ambas entran luego a h(u,v)=u+2v. Se ilumina cada derivada local y las matrices Jacobianas se multiplican para obtener la derivada total.

**Formulación y datos en pantalla**

g(x)=(x²,e^x), h(u,v)=u+2v; d(h∘g)/dx=[1,2]·[2x,e^x]ᵀ=2x+2e^x.

**Qué debe comprenderse**

La regla de la cadena compone sensibilidades locales mediante producto de Jacobianos.

**Fidelidad**

El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.

## Escena 8 — La curvatura aparece en el Hessiano

**Intención narrativa**

Interpretar segundas derivadas como variación del gradiente y aproximación cuadrática.

**Narración**

El plano tangente explica el primer cambio, pero no toda la forma de la superficie. ¿El gradiente cambia rápido? ¿La curvatura es igual en todas las direcciones? El Hessiano reúne las segundas derivadas parciales y describe cómo cambia el gradiente. Cerca de un punto, permite construir una aproximación cuadrática. En optimización será decisivo para distinguir un valle, una cima o una silla.

**Dirección visual**

La superficie se observa desde el punto. Dos cortes perpendiculares muestran curvaturas distintas; una matriz simétrica aparece como resumen. La escena no clasifica aún un óptimo, solo anticipa que curvatura local cambia la estrategia.

**Formulación y datos en pantalla**

H_f=[[f_xx,f_xy],[f_yx,f_yy]]. Para f=x²+2y²: H=diag(2,4).

**Qué debe comprenderse**

El Hessiano aporta información de segundo orden que el gradiente no contiene.

**Fidelidad**

Si f es de clase C² cerca del punto, el teorema de Schwarz garantiza f_xy=f_yx y el Hessiano es simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.

## Escena 9 — El Jacobiano también guía la búsqueda de una raíz

**Intención narrativa**

Incluir el uso de Newton multivariable para sistemas no lineales sin confundirlo con Newton de optimización.

**Narración**

El Jacobiano también puede corregir un sistema de ecuaciones no lineales. Cerca de una aproximación, reemplazamos el sistema por su modelo lineal y buscamos un desplazamiento que cancele el residuo. En cada iteración resolvemos un sistema lineal con el Jacobiano; no calculamos su inversa. Este es Newton para raíces. Es distinto del paso de Newton para minimizar una función: aquí queremos que varias ecuaciones valgan cero, no reducir directamente un objetivo.

**Dirección visual**

Se dibuja la intersección de una circunferencia con una recta. El punto inicial genera dos residuos; el Jacobiano aproxima ambas curvas por sus tangentes y el sistema lineal determina un desplazamiento hacia una intersección. Se muestra el residuo decreciendo y se etiqueta el objetivo F(x)=0.

**Formulación y datos en pantalla**

F(u,v)=(u²+v²−1, u−v−0.2); J=[[2u,2v],[1,−1]]; J_F(x_k)s_k=−F(x_k); x_(k+1)=x_k+s_k.

**Qué debe comprenderse**

El Jacobiano convierte un problema no lineal local en una corrección lineal; el residuo indica qué tan satisfecha está la ecuación.

**Fidelidad**

Cuaderno 8. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.

## Escena 10 — Los errores de medición también se transforman

**Intención narrativa**

Mostrar la propagación lineal de errores acotados usando el Jacobiano.

**Narración**

Si las entradas de un modelo son mediciones con errores acotados, las salidas también tendrán errores. Cerca de un punto, el Jacobiano transforma la caja de entradas posibles en un paralelogramo de salidas posibles. Sumando los valores absolutos de cada fila obtenemos una cota para el error de cada salida, y cada término dice cuánto aporta cada medición. Es una aproximación lineal local: cuando los errores no son pequeños, el borde real se curva y se sale un poco del paralelogramo.

**Dirección visual**

Una caja de entradas alrededor de (2, 3) pasa por la matriz J y se convierte en un paralelogramo en el plano de salidas. Encima se dibuja el borde exacto, levemente curvo, y un rectángulo punteado con la cota por componentes. Los vértices exactos se marcan con sus valores.

**Formulación y datos en pantalla**

|Δy|≲|J|δ. Ejemplo del Cuaderno 6, §6: g(x)=(x₁+2x₂, x₁x₂), x=(2, 3), δ=(0,2; 0,3), J=[[1,2],[3,2]]; cota lineal (0,8; 1,2); vértices exactos de la segunda salida +1,26 y −1,14; la diferencia 0,06 es δ₁δ₂.

**Qué debe comprenderse**

El Jacobiano conecta derivadas, sensibilidad y errores de medición, y señala qué medición conviene mejorar.

**Fidelidad**

Propagación de primer orden de errores acotados, sin supuestos probabilísticos; la cota por componentes es más pesimista que el paralelogramo.

## Escena 11 — De la pendiente local a una decisión

**Intención narrativa**

Cerrar y preparar optimización multivariable.

**Narración**

Ya tenemos tres escalas de información: las parciales describen cambios coordenados, el gradiente resume la dirección de crecimiento, y el Hessiano describe cómo cambia esa dirección. Con estas piezas podemos pasar de preguntar cuánto cambia una función a decidir dónde conviene que esté un sistema. En el siguiente video veremos cómo se construye esa decisión cuando queremos minimizar, maximizar o respetar restricciones.

**Dirección visual**

Se reúnen en una sola superficie la curva de nivel, el gradiente, el plano tangente y el Hessiano en paneles sincronizados. La flecha de descenso se mantiene como puente a V011.

**Formulación y datos en pantalla**

Primer orden: ∇f. Segundo orden: H_f. Aproximación: f(x+h)≈f(x)+∇fᵀh+½hᵀH_fh.

**Qué debe comprenderse**

V010 establece el lenguaje local que V011 utilizará para optimizar.

**Fidelidad**

No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
