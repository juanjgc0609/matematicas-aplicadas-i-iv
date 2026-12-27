# V025 — Los puntos donde nada cambia no cuentan toda la historia

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U3  
**ID curricular:** `VID-MAIV-U3-01`  
**Resultado de aprendizaje:** RA4  
**Cuadernos:** Cuaderno 12 (sistemas autónomos y péndulo); Cuaderno 13 (Jacobiana y linealización); Cuaderno 14 (Lotka–Volterra y competencia)  
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración  
**Entregas:** Entrega 4 — Retratos de fase, Euler vectorial y eventos (depredador–presa con Jacobiana); Entrega 5 — Sistemas no lineales, poblaciones y energía (equilibrios y linealización del péndulo)  
**Simuladores:** `simulador_no_lineal.html`; `simulador_modelos_poblacionales.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 573 palabras; 3,95 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo localizar estados de equilibrio de dos poblaciones y saber si las trayectorias regresan, se alejan o giran alrededor de ellos?

## Propósito didáctico

Explicar sistemas autónomos no lineales en el plano, campos vectoriales, equilibrios, nulclinas, Jacobiana, linealización local y el límite de las conclusiones globales.

## Escena 1 — Dos poblaciones cambian al interactuar

**Narración**

Imaginemos una población de presas y otra de depredadores. Si hay muchas presas, los depredadores encuentran alimento; si los depredadores aumentan demasiado, la población de presas cae; después, los propios depredadores pueden quedarse sin alimento. Ninguna de las dos poblaciones evoluciona aislada. Para describirlas necesitamos dos variables de estado y dos tasas que dependen de ambas.

**Dirección visual**

Mostrar dos poblaciones como contadores que crecen y decrecen. Cuando una cambia, la otra reacciona con retraso. Introducir R(t) y F(t) sin poner aún las ecuaciones. Pregunta: «¿en qué combinación dejarían de cambiar ambas al mismo tiempo?»

**Formulación y datos en pantalla**

`R(t): presas; F(t): depredadores; sistema autónomo.`

**Qué debe comprenderse**

La interacción acopla las tasas: cada derivada depende del estado de ambas poblaciones.

**Fidelidad**

Descripción cualitativa del modelo de Lotka–Volterra del Cuaderno 14; los contadores no representan datos medidos.

## Escena 2 — El campo vectorial describe todas las direcciones posibles

**Narración**

En cada estado, es decir, para cada par de valores de presas y depredadores, el modelo asigna un vector de velocidades: cuánto cambia la presa y cuánto cambia el depredador en ese instante. Ese vector no es la trayectoria; es la dirección en la que empezaría a moverse una solución si pasara por ese punto. Al dibujar muchos vectores construimos el campo vectorial. Las curvas solución deben seguir esas flechas, pero no son las flechas mismas.

**Dirección visual**

Construir el plano de fase con R horizontal (0 a 1000) y F vertical (0 a 10 000). Colocar flechas calculadas desde el sistema; después trazar algunas curvas que sigan el campo. Diferenciar el vector local de la trayectoria global. Mantener la escala y la región física R,F≥0. Usar G para el campo, porque F ya nombra a los depredadores.

**Formulación y datos en pantalla**

`X′=G(X), X=(R,F); G(R,F)=(0.1R−0.00002RF, 0.0001RF−0.04F).`

**Qué debe comprenderse**

El campo asigna una velocidad instantánea a cada estado; las trayectorias integran ese campo en el tiempo.

**Fidelidad**

El campo se denota G para no confundirlo con la población de depredadores F. Las flechas se calculan con el modelo del Cuaderno 14 y se normalizan solo en longitud.

## Escena 3 — Las nulclinas separan dónde sube y dónde baja cada población

**Narración**

Para el modelo clásico del cuaderno, la tasa de las presas se anula cuando no hay presas o cuando hay cinco mil depredadores. La tasa de los depredadores se anula cuando no hay depredadores o cuando hay cuatrocientas presas. Esas curvas se llaman nulclinas. No son trayectorias ni necesariamente equilibrios: cada una hace cero una sola componente del vector de velocidad.

**Dirección visual**

Escribir el modelo y factorizar R′=R(0.1−0.00002F), F′=F(0.0001R−0.04). Dibujar las nulclinas R=0, F=5000, F=0 y R=400. En cada región, colocar flechas con los signos de R′ y F′: abajo a la izquierda (R′>0, F′<0), abajo a la derecha (R′>0, F′>0), arriba a la derecha (R′<0, F′>0), arriba a la izquierda (R′<0, F′<0). Evitar convertir una nulclina en una solución.

**Formulación y datos en pantalla**

`R′=0: R=0 o F=5000; F′=0: F=0 o R=400; signos por región: (R<400,F<5000): R′>0, F′<0; (R>400,F<5000): R′>0, F′>0; (R>400,F>5000): R′<0, F′>0; (R<400,F>5000): R′<0, F′<0.`

**Qué debe comprenderse**

Una nulclina anula una componente de la velocidad; un equilibrio requiere que ambas componentes sean cero.

**Fidelidad**

Parámetros del Cuaderno 14 (celda -004): α=0.1, β=0.00002, δ=0.0001, γ=0.04. Los signos por región se verificaron numéricamente.

## Escena 4 — Los equilibrios son intersecciones simultáneas

**Narración**

Un equilibrio aparece donde ambas tasas se anulan a la vez. En este modelo hay dos: el origen, donde ninguna población existe, y el punto de coexistencia, con cuatrocientas presas y cinco mil depredadores. En el segundo punto no significa que las poblaciones sean pequeñas ni que no haya interacción; significa que los aumentos y disminuciones se compensan exactamente en ese estado.

**Dirección visual**

Iluminar las intersecciones de ambas familias de nulclinas: (0,0) y (400,5000). En el segundo, colocar una burbuja «R′=0 y F′=0». Mostrar la región de signos alrededor y una trayectoria cercana que gira en sentido antihorario.

**Formulación y datos en pantalla**

`(R*,F*)=(0,0) y (400,5000); G(X*)=0.`

**Qué debe comprenderse**

Equilibrio significa G(X*)=0; no significa que el sistema esté ausente de actividad en todo el entorno.

**Fidelidad**

Equilibrios calculados simbólicamente. El origen es una silla (autovalores 0.1 y −0.04), pero el episodio se concentra en el punto de coexistencia.

## Escena 5 — La Jacobiana aproxima el campo cerca del equilibrio

**Narración**

La matriz de derivadas parciales del campo se llama Jacobiana. Evaluada en un equilibrio, describe la mejor aproximación lineal local del sistema no lineal. Para el punto de coexistencia, sus autovalores son puramente imaginarios. La linealización muestra un centro en el modelo lineal, pero ese resultado por sí solo no basta para clasificar todo sistema no lineal con autovalores sobre el eje imaginario. Necesitamos más información.

**Dirección visual**

Acercar la cámara al equilibrio (400,5000). Dibujar pequeñas flechas del campo real y de su aproximación lineal; cuanto más lejos, más difieren. Mostrar la Jacobiana [[0,−0.008],[0.5,0]] y los autovalores ±0.0632456i. Etiquetar «linealización local; no es conclusión global automática».

**Formulación y datos en pantalla**

`J(400,5000)=[[0,−0.008],[0.5,0]]; λ=±i√0.004≈±0.0632456i; período lineal 2π/√0.004≈99.35.`

**Qué debe comprenderse**

La Jacobiana describe el comportamiento de primer orden cerca del equilibrio; los casos no hiperbólicos exigen cuidado.

**Fidelidad**

El equilibrio de coexistencia no es hiperbólico: la linealización no decide por sí sola entre centro y foco del sistema no lineal. La Jacobiana es la del Cuaderno 14.

## Escena 6 — Aquí existe una cantidad que permanece constante

**Narración**

En el modelo clásico de Lotka-Volterra existe una función de las dos poblaciones que se conserva a lo largo de las soluciones. Sus curvas de nivel rodean el equilibrio de coexistencia y explican por qué toda trayectoria con ambas poblaciones positivas forma una órbita cerrada en lugar de acercarse a un punto. Esto resuelve la duda que los autovalores imaginarios dejaban abierta. Pero también revela una limitación: el modelo ideal no incorpora capacidad de carga ni otros mecanismos que puedan amortiguar las oscilaciones.

**Dirección visual**

Mostrar la función invariante del modelo y sus curvas de nivel alrededor del punto de coexistencia. Una partícula recorre una curva cerrada y vuelve al mismo estado (período ≈99.4 para órbitas pequeñas). No interpretar el centro como atractor: las órbitas no convergen hacia el equilibrio. Añadir el rótulo «modelo ideal de Lotka–Volterra».

**Formulación y datos en pantalla**

`R′=αR−βRF, F′=δRF−γF con α=0.1, β=0.00002, δ=0.0001, γ=0.04; H=δR−γ ln R+βF−α ln F constante para R,F>0.`

**Qué debe comprenderse**

La cantidad conservada ofrece información que la linealización sola no proporciona.

**Fidelidad**

H es estrictamente convexa en el primer cuadrante con mínimo único en (400,5000), de modo que todas sus curvas de nivel son cerradas, no solo las cercanas. dH/dt=0 se verificó simbólicamente.

## Escena 7 — Local no significa global

**Narración**

La linealización responde cómo se comportan las trayectorias suficientemente cerca de un equilibrio hiperbólico. No determina por sí sola qué ocurre desde cualquier condición inicial. En otros sistemas no lineales pueden coexistir regiones de atracción, separatrices, varios equilibrios y trayectorias que salen del dominio físico. Además, los parámetros y supuestos biológicos del modelo son idealizaciones. Una clasificación local debe decir explícitamente hasta dónde llega su conclusión.

**Dirección visual**

Comparar el acercamiento local alrededor del equilibrio con el plano completo. Dibujar una trayectoria cercana y otra que parte lejos; mostrar que la aproximación lineal pierde fidelidad al alejarse. Para los fenómenos globales (separatrices, varios equilibrios) usar como ilustración el modelo de competencia del Cuaderno 14, rotulado «otro sistema». Rótulos «local», «global», «dominio físico» y «supuestos del modelo».

**Formulación y datos en pantalla**

`Cuaderno 13: teorema de linealización aplicable bajo hipótesis de hiperbolicidad; en Lotka–Volterra el primer cuadrante es invariante.`

**Qué debe comprenderse**

La linealización es una herramienta local; no sustituye el análisis global ni la validación del modelo.

**Fidelidad**

En Lotka–Volterra las trayectorias no salen del primer cuadrante; las separatrices y la salida del dominio físico se refieren a otros sistemas no lineales, como el de competencia del Cuaderno 14.

## Escena 8 — Explorar un sistema exige mirar más de una gráfica

**Narración**

En el simulador de sistemas no lineales y en el Cuaderno catorce podrás cambiar condiciones iniciales y parámetros y observar cómo se mueven las nulclinas, los equilibrios y las trayectorias. En el Laboratorio tres estudiarás los equilibrios y una cantidad conservada de un modelo epidémico. El simulador usa otros parámetros y otra escala, pero la misma estructura de nulclinas y equilibrios. La gráfica temporal responde cómo cambia una población; el retrato de fase muestra cómo evoluciona el estado conjunto. Ninguna vista basta por sí sola. La interpretación debe conectar ambas con el modelo, sus hipótesis y el alcance local o global del argumento.

**Dirección visual**

Montaje de tres vistas sincronizadas: R(t), F(t), retrato de fase y nulclinas, con captura del simulador de sistemas no lineales (equilibrio de coexistencia en (γ/δ, α/β)=(20,10) con sus valores por defecto). Cambiar un parámetro y mostrar qué cambia y qué permanece. Cierre con la pregunta «¿qué puedes concluir del equilibrio y desde qué región de estados?»

**Formulación y datos en pantalla**

`RA4; Cuaderno 14; Entrega 4 y Entrega 5; simulador_no_lineal.html (α=1, β=0.1, δ=0.075, γ=1.5; equilibrio (20,10)); simulador_modelos_poblacionales.html.`

**Qué debe comprenderse**

La exploración útil combina modelo, nulclinas, retrato de fase, condiciones iniciales y límites.

**Fidelidad**

El Laboratorio 3 trabaja equilibrios, Jacobiano y una cantidad conservada en un modelo SIR, no el modelo presa–depredador del video. El simulador no alcanza β=0.00002 (mínimo 0.02) y no reproduce el equilibrio (400,5000); se declara como otra escala de la misma estructura.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. El ejemplo de Lotka–Volterra es el del Cuaderno 14. La Entrega 4 trabaja un depredador–presa con crecimiento logístico y Jacobiana, y la Entrega 5 la linealización del péndulo; ninguna usa los parámetros del video.

### Materiales y simuladores

El cierre remite al Cuaderno 14, a los simuladores y al Laboratorio 3 (equilibrios de un modelo SIR). `simulador_no_lineal.html` usa variables x e y, valores por defecto α=1, β=0.1, δ=0.075 y γ=1.5 (equilibrio (20,10)) y β mínimo 0.02, por lo que no reproduce (400,5000). `simulador_modelos_poblacionales.html` también usa otra escala.

### Notación

El campo vectorial se escribe G porque F nombra a los depredadores.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 56 | 23 | 0:00 |
| 2 | 76 | 31 | 0:23 |
| 3 | 61 | 25 | 0:55 |
| 4 | 62 | 26 | 1:20 |
| 5 | 66 | 27 | 1:46 |
| 6 | 83 | 34 | 2:13 |
| 7 | 66 | 27 | 2:47 |
| 8 | 88 | 36 | 3:14 |
| Total | 558 | 231 | |
