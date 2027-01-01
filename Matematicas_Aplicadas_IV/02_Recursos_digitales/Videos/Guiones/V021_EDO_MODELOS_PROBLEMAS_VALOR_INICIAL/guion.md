# V021 — La ley del cambio no es la trayectoria

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U1  
**ID curricular:** `VID-MAIV-U1-01`  
**Resultado de aprendizaje:** RA1  
**Cuadernos:** Cuaderno 1 — Ecuaciones diferenciales: modelos y soluciones; Cuaderno 2 — Análisis cualitativo: campos de direcciones y línea de fase; Cuaderno 3 — Sistemas de ecuaciones diferenciales de primer orden (puente hacia los sistemas)  
**Laboratorio:** Laboratorio 1 — EDO y métodos numéricos de orden superior  
**Entregas:** Entrega 1 — Modelos de primer orden y análisis cualitativo  
**Simuladores:** `simulador_modelos_pvi.html`; `simulador_edo_campos.html`; `simulador_problema_valor_inicial.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 648 palabras; 4,47 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Qué información hace falta para convertir una ley de cambio en una trayectoria concreta, y qué puede impedir que esa trayectoria exista para todo tiempo?

## Propósito didáctico

Introducir la formulación de EDO y problemas de valor inicial desde una variable de estado, la ley de cambio y la condición inicial; distinguir modelos lineales y no lineales, equilibrio, campo de direcciones, existencia, unicidad e intervalo maximal sin repetir separación de variables ni Euler escalar de Matemáticas Aplicadas I.

## Escena 1 — La temperatura inicial no cuenta toda la historia

**Narración**

Un componente electrónico acaba de salir de una prueba. El sensor marca ochenta y cinco grados y el ambiente está a veintidós. Si mañana probamos otro componente que también parte de ochenta y cinco grados, ¿obtendremos exactamente la misma curva? No necesariamente: conocer el punto de partida no basta. Necesitamos una regla que diga cómo cambia la temperatura cuando el componente está a cada temperatura posible. Esa regla es el modelo; la curva que veremos después es una solución del modelo.

**Dirección visual**

Abrir con un termograma muy simple de un componente y un termómetro en 85 °C; el ambiente queda marcado en 22 °C. Congelar la lectura inicial. Mostrar dos trayectorias que parten del mismo punto y corresponden a dos componentes distintos (k=0.08 min⁻¹ y k=0.15 min⁻¹), sin adjudicarles todavía una ley. La pregunta aparece antes de que entre la ecuación. No usar sombreado de temperatura espacial: el modelo es de una sola temperatura de estado.

**Formulación y datos en pantalla**

`Componente en prueba; T0=85 °C; Ta=22 °C; dos componentes con k=0.08 min⁻¹ y k=0.15 min⁻¹ como comparación conceptual.`

**Qué debe comprenderse**

La condición inicial fija el estado de partida, pero la ley de cambio determina la evolución.

**Fidelidad**

Las dos curvas corresponden a componentes distintos (valores de k distintos); con la misma ley y el mismo dato inicial la solución es única, como se establece en la Escena 6. T0=85 °C, Ta=22 °C y k=0.08 min⁻¹ son los datos de la Entrega 1; k=0.15 min⁻¹ es un valor ilustrativo de contraste.

## Escena 2 — De la observación a una ley de cambio

**Narración**

La variable de estado es la temperatura del componente, el tiempo es la variable independiente y la constante ka mide qué tan rápido responde el componente. La hipótesis de Newton dice que la rapidez de cambio es proporcional a la diferencia con el ambiente. Por eso la derivada es negativa cuando el componente está más caliente y positiva si estuviera más frío. El parámetro ka tiene unidades de inverso del tiempo: no es una temperatura ni una tasa con unidades de grados.

**Dirección visual**

Construir el diagrama variable → estado → ley. La flecha de cambio apunta hacia abajo si T>Ta y hacia arriba si T<Ta. Introducir gradualmente dT/dt=−k(T−Ta), k>0. Mostrar unidades: si t está en minutos, k se mide en min⁻¹ (en la Entrega 1, k=0.08 min⁻¹). Separar visualmente variable, parámetro y condición inicial con tres colores fijos que se mantienen en todo el episodio.

**Formulación y datos en pantalla**

`dT/dt=−k(T−Ta), k>0; T(0)=T0; k en min⁻¹ (Entrega 1: k=0.08 min⁻¹).`

**Qué debe comprenderse**

La forma del lado derecho codifica el mecanismo: el cambio apunta hacia el equilibrio y su magnitud depende de la distancia a él.

**Fidelidad**

La ley de Newton supone ambiente constante, coeficiente constante y temperatura uniforme del componente (Cuaderno 1). El signo de la derivada se deduce de k>0; k no se presenta como una tasa en grados por minuto.

## Escena 3 — Una ecuación diferencial admite muchas trayectorias

**Narración**

La ecuación por sí sola no indica desde qué temperatura empieza la prueba. Una familia de soluciones reúne todos los movimientos compatibles con la misma ley; la condición inicial selecciona uno. Escribimos un problema de valor inicial: una ecuación para la derivada y un valor de la variable en un instante. En este curso no volveremos a convertir la ecuación en una integral paso a paso: nos interesa qué significa el dato inicial y qué garantías tenemos sobre la trayectoria que selecciona.

**Dirección visual**

Mostrar una familia de curvas solución T(t)=22+(T0−22)e^(−0.08t) para T0 entre 10 y 90 °C; resaltar la curva con T(0)=85. Poner la condición inicial como una chincheta sobre el eje vertical. Escribir y′=f(t,y), y(t0)=y0 y luego adaptarlo a T. Nota visual breve: «ley + estado inicial → trayectoria». No reexplicar el procedimiento de separación de variables.

**Formulación y datos en pantalla**

`y′=f(t,y), y(t0)=y0; familia T(t)=Ta+(T0−Ta)e^(−kt); curva resaltada T(0)=85 °C.`

**Qué debe comprenderse**

Un problema de valor inicial contiene la ley y el estado inicial; ambos son parte del modelo.

**Fidelidad**

La familia de soluciones se muestra como resultado conocido del Cuaderno 1; no se rehace la separación de variables, que pertenece a Matemáticas Aplicadas I. Las curvas se calculan con la fórmula, no se dibujan a mano.

## Escena 4 — El campo de direcciones muestra el comportamiento antes de resolver

**Narración**

Cada punto del plano de tiempo y estado tiene asociada una pendiente. El campo de direcciones dibuja muchas de esas pendientes a la vez. Donde la temperatura del componente coincide con la del ambiente, la pendiente es cero: esa línea es un equilibrio. Por encima, las flechas apuntan hacia abajo; por debajo, apuntan hacia arriba. Sin conocer una fórmula explícita podemos anticipar que las soluciones se acercan al ambiente.

**Dirección visual**

Construir un campo de segmentos en el plano (t,T) con k=0.08 min⁻¹ y Ta=22 °C. Resaltar la recta horizontal T=Ta. Animar pequeñas curvas tangentes al campo desde distintos valores iniciales (10, 40, 85 °C). No unir segmentos arbitrariamente: cada curva debe seguir la dirección local. Mostrar que las soluciones que comienzan por encima o por debajo se aproximan a Ta.

**Formulación y datos en pantalla**

`T′=−k(T−Ta); equilibrio T=Ta=22 °C; k=0.08 min⁻¹.`

**Qué debe comprenderse**

El campo permite leer tendencias cualitativas y equilibrios sin calcular una fórmula explícita.

**Fidelidad**

Campo de direcciones como en el Cuaderno 2; las curvas se obtienen integrando el campo y deben ser tangentes a los segmentos. El simulador de campos del curso usa otro modelo (logístico), por lo que no se presenta como la misma figura.

## Escena 5 — La misma condición inicial puede tener destinos muy distintos

**Narración**

Para entender por qué la ley importa, comparemos ahora dos modelos matemáticos. En uno, lineal como el de enfriamiento, la tasa disminuye cuando el estado se acerca a un equilibrio. En otro, no lineal, ye prima es ye al cuadrado. Si empezamos con ye igual a uno, la segunda solución crece sin límite cuando el tiempo se acerca a uno. No es un fallo del dibujo: la solución deja de ser finita en ese instante. Una ecuación diferencial no garantiza por sí sola una trayectoria global para siempre.

**Dirección visual**

Cortar del modelo térmico a un panel de contraste explícitamente rotulado «otro modelo, no el mismo componente»: y′=y², y(0)=1. Dibujar la curva y=1/(1−t) para 0≤t<1, acercándose a una asíntota vertical en t=1. Mantener el primer modelo como trayectoria acotada en miniatura. La comparación es conceptual; no atribuir y′=y² al componente electrónico.

**Formulación y datos en pantalla**

`y′=y², y(0)=1; y(t)=1/(1−t), intervalo maximal (−∞,1).`

**Qué debe comprenderse**

La existencia puede limitarse a un intervalo maximal; una solución puede explotar en tiempo finito.

**Fidelidad**

El ejemplo y′=y² con y(0)=1 es el del Cuaderno 1 (sección 6). Rotularlo como otro modelo; el componente térmico no explota. El intervalo maximal es (−∞,1).

## Escena 6 — Existencia y unicidad responden preguntas distintas

**Narración**

Antes de simular conviene saber si el dato inicial determina una sola evolución. El teorema de existencia y unicidad responde: si la función del lado derecho y su derivada respecto del estado son continuas cerca del dato inicial, hay una única solución en algún intervalo alrededor del instante inicial. El teorema no dice cuán largo es ese intervalo: el ejemplo anterior cumple las hipótesis y aun así deja de existir al llegar a uno. Su consecuencia geométrica se usa todo el tiempo: dos soluciones distintas no se cruzan. Y cuando la hipótesis falla, la unicidad puede perderse.

**Dirección visual**

Mostrar dos puertas distintas: «¿existe?» y «¿es única?». Colocar las hipótesis del teorema como sello de garantía local. Hacer zoom a la trayectoria de y′=y² que se aproxima a t=1 y mostrar «local no significa global». Después, un haz de soluciones que no se cruzan y, como contraste, las dos soluciones y≡0 y y=t³ que salen del mismo dato en y′=3y^{2/3}.

**Formulación y datos en pantalla**

`f y ∂f/∂y continuas cerca de (t0,y0) ⇒ una única solución en algún intervalo alrededor de t0. y′=y², y(0)=1: y=1/(1−t), t<1. y′=3y^{2/3}, y(0)=0: y≡0 y y=t³.`

**Qué debe comprenderse**

La continuidad de f y de ∂f/∂y garantiza existencia y unicidad local; no asegura existencia global, y su consecuencia geométrica es que las soluciones no se cruzan.

**Fidelidad**

Hipótesis suficientes, no necesarias, como en el Cuaderno 2, sección 3. No nombrar teoremas de existencia sin unicidad ni condiciones de Lipschitz, que el curso no desarrolla.

## Escena 7 — Un modelo también tiene supuestos y límites

**Narración**

La solución matemática responde a las hipótesis que elegimos. En el enfriamiento supusimos ambiente constante y coeficiente de transferencia constante; si el ambiente cambia, si la potencia interna varía o si la temperatura no es uniforme, el modelo debe ampliarse. La calidad de un integrador no corrige una ecuación física mal formulada. Antes de confiar en una trayectoria hay que preguntar qué representa cada parámetro y qué mecanismos quedaron fuera.

**Dirección visual**

Volver al componente. Mostrar tres etiquetas de supuestos: Ta constante, k constante, temperatura uniforme. Desactivar una a una y marcar «el modelo cambia». Evitar mostrar una simulación 3D de gradientes internos, porque la EDO de una sola variable no los describe.

**Formulación y datos en pantalla**

`Supuestos del modelo de enfriamiento: Ta constante, k constante, temperatura uniforme; no añadir parámetros ausentes.`

**Qué debe comprenderse**

La solución exacta o numérica solo es válida dentro del modelo y sus supuestos.

**Fidelidad**

No se introducen parámetros que el modelo no tiene; la ampliación del modelo se menciona, no se desarrolla. La Entrega 1 pide contrastar el valor nominal de k con mediciones, coherente con esta advertencia.

## Escena 8 — Del estado escalar al sistema de estados

**Narración**

Un solo estado basta para algunos procesos. En otros, conocer la posición sin conocer la velocidad no determina el movimiento; necesitamos ambas variables. Entonces una ecuación de segundo orden se reescribe como un sistema de primer orden. Esa transición la desarrollaremos en el bloque de sistemas: varias variables de estado, varias tasas acopladas y una trayectoria en el plano de fase. Por ahora, la idea fundamental queda establecida: una dinámica se construye con variables, ley, parámetros y condición inicial.

**Dirección visual**

El componente se transforma en un esquema de masa y resorte pequeño. Mostrar x(t) y v(t) como dos lecturas de estado; no desarrollar aún la matriz A ni los autovalores (eso pertenece a V023, U2-01). Cerrar con una trayectoria en el plano de estado, rotulada «próximo bloque: sistemas».

**Formulación y datos en pantalla**

`X=(x,v) como anticipo; sin derivar todavía el sistema matricial.`

**Qué debe comprenderse**

El estado debe contener la información suficiente para determinar la evolución dentro del modelo.

**Fidelidad**

Es un anticipo del bloque de sistemas (Cuaderno 5 y V023); no se presentan ecuaciones de movimiento ni valores numéricos que se usen después.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. Los datos del componente (85 °C, 22 °C, k=0.08 min⁻¹) coinciden con la Entrega 1 para que el estudiante reconozca el problema. El ejemplo de explosión en tiempo finito procede del Cuaderno 1 y se rotula siempre como otro modelo.

### Materiales y simuladores

El Laboratorio 1 modela la caída de un paracaidista y compara Euler, Heun y RK4; el video no le atribuye actividades concretas. `simulador_modelos_pvi.html` implementa el modelo de Newton con T0 y Ta entre 5 y 50 °C, de modo que el caso de 85 °C no se reproduce tal cual: en el simulador se explora la misma estructura (equilibrio Ta y constante de tiempo 1/k). `simulador_edo_campos.html` muestra campos de direcciones de un modelo logístico, distinto del enfriamiento.

### Notas de locución

Lipschitz se pronuncia «lípshits». «Ye» y «ka» se escriben así para que el motor de voz no confunda la variable con la conjunción ni lea letras sueltas.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 81 | 34 | 0:00 |
| 2 | 82 | 34 | 0:34 |
| 3 | 82 | 34 | 1:07 |
| 4 | 69 | 29 | 1:41 |
| 5 | 88 | 36 | 2:10 |
| 6 | 84 | 35 | 2:46 |
| 7 | 70 | 29 | 3:21 |
| 8 | 79 | 33 | 3:50 |
| Total | 635 | 263 | |
