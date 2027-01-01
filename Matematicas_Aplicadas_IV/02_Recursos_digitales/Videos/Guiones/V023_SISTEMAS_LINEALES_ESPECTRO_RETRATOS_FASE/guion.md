# V023 — El movimiento completo está escondido en una matriz

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U2  
**ID curricular:** `VID-MAIV-U2-01`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 3 — Sistemas de ecuaciones diferenciales de primer orden; Cuaderno 5 — Sistemas lineales: autovalores y exponencial de una matriz; Cuaderno 6 — Sistemas lineales planos: retratos de fase y estabilidad; Cuaderno 7 — Sistemas masa–resorte: oscilaciones libres y forzadas  
**Laboratorio:** Laboratorio 2 — Sistemas lineales, estabilidad y rigidez  
**Entregas:** Entrega 3 — Sistemas lineales, exponencial de una matriz y retratos de fase; Entrega 4 — Oscilaciones, estabilidad numérica y rigidez  
**Simuladores:** `simulador_masa_resorte.html`; `simulador_retratos_fase_lineales.html`; `simulador_sistemas_lineales.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 628 palabras; 4,33 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede la misma estructura mecánica pasar de oscilar a regresar sin oscilación, y qué tienen que ver esos cambios con los autovalores de una matriz?

## Propósito didáctico

Construir la representación matricial de sistemas lineales de EDO, interpretar autovalores y autovectores geométricamente y clasificar nodos, focos, centros, sillas y casos repetidos mediante retratos de fase y lectura física.

## Escena 1 — Una masa no tiene una sola variable de estado

**Narración**

Una masa unida a un resorte se desplaza, se detiene, cruza el equilibrio y quizá vuelve a pasar por él. Si solo conocemos su posición, no sabemos si está avanzando hacia la derecha o regresando hacia la izquierda. Necesitamos también su velocidad. La posición y la velocidad forman el estado del sistema. Con ellas podemos describir el movimiento completo en un punto del plano, no solo una curva contra el tiempo.

**Dirección visual**

Mostrar la masa y el resorte del Cuaderno 7 (m=1, k=4). La masa pasa por x=0 dos veces: en una va a la derecha y en otra a la izquierda. Congelar ambos instantes y revelar velocidades distintas. Ejes x(t) y v(t) como dos componentes del estado y, al final, el punto (x,v) en el plano de fase.

**Formulación y datos en pantalla**

`Estado X=(x,v); m x″+βx′+kx=0.`

**Qué debe comprenderse**

Para describir el movimiento de segundo orden como sistema de primer orden se necesitan posición y velocidad.

**Fidelidad**

El esquema mecánico es el del Cuaderno 7; el simulador de masa y resorte permite repetir la observación con amortiguamiento entre 0 y 5 y rigidez entre 0.25 y 4.

## Escena 2 — Newton convierte las fuerzas en una ley de estado

**Narración**

La fuerza del resorte apunta en sentido contrario al desplazamiento y la fuerza de amortiguamiento se opone a la velocidad. Con la segunda ley de Newton, la suma de fuerzas determina la aceleración. Si definimos la velocidad como la derivada de la posición, obtenemos dos ecuaciones de primer orden: una para la posición y otra para la velocidad. La matriz reúne cómo cada variable influye sobre la tasa de cambio de ambas.

**Dirección visual**

Dibujar las fuerzas del resorte −kx, del amortiguador −βv y, si se activa, la fuerza externa. Transformar m x″+βx′+kx=F(t) en X′=AX+g(t), con X=(x,v). Mantener cada signo junto a su fuerza y el parámetro m como divisor de la aceleración.

**Formulación y datos en pantalla**

`A=[[0,1],[−k/m,−β/m]]; g(t)=(0,F(t)/m).`

**Qué debe comprenderse**

La forma matricial no cambia la dinámica; organiza el acoplamiento entre variables de estado.

**Fidelidad**

Convención de signos del Cuaderno 7 (x medido desde el equilibrio, amortiguamiento −βx′). La reescritura es exacta; no introduce aproximaciones.

## Escena 3 — Los autovalores son las tasas naturales del sistema

**Narración**

Si retiramos la fuerza externa, el sistema se escribe así: la derivada del estado es igual a la matriz A por el estado. Buscamos modos que cambien de forma exponencial: un vector propio conserva su dirección y su amplitud se multiplica por una exponencial cuyo exponente es el autovalor multiplicado por el tiempo. Los autovalores indican si un modo crece, decae u oscila. La matriz no solo contiene coeficientes: su espectro organiza los movimientos que el sistema puede combinar.

**Dirección visual**

Mostrar un vector en dirección propia que se estira o contrae sin cambiar de orientación. Después superponer dos modos. Introducir e^{λt} y Av=λv y luego el polinomio característico de A. No tratar un autovalor como si fuera por sí mismo una trayectoria completa.

**Formulación y datos en pantalla**

`X′=AX; modo X(t)=v e^{λt} con Av=λv; det(A−λI)=0; solución general según la estructura espectral.`

**Qué debe comprenderse**

Los modos propios explican la dinámica lineal homogénea y la solución combina sus contribuciones.

**Fidelidad**

La solución modal vale para matrices diagonalizables; el caso defectivo se trata en la Escena 6. El exponente es λt, no λ.

## Escena 4 — Un mismo resorte puede ser centro, foco o nodo

**Narración**

En el modelo del cuaderno, la masa vale uno y la constante del resorte vale cuatro. Sin amortiguamiento, la energía no se disipa y las órbitas son cerradas: aparece un centro. Con amortiguamiento pequeño, por ejemplo beta igual a cero coma cinco, los autovalores son complejos con parte real negativa y la trayectoria es una espiral que entra: un foco estable. Con amortiguamiento crítico, beta igual a cuatro, la respuesta regresa sin oscilar; con beta igual a cinco aparecen dos modos reales de decaimiento y un nodo estable.

**Dirección visual**

Mantener la misma masa y resorte; variar β por los valores 0, 0.5, 4 y 5 con el simulador de masa y resorte (amortiguamiento c=β). Mostrar: β=0, autovalores ±2i y órbitas cerradas; β=0.5, λ=−0.25±1.984i y espiral entrante; β=4, raíz doble −2 y caso crítico (matriz defectiva, bloque de Jordan); β=5, autovalores −1 y −4, nodo estable. Las unidades son las del modelo del cuaderno; los valores se presentan como escenarios del simulador, no como mediciones.

**Formulación y datos en pantalla**

`m=1, k=4; β=0, 0.5, 4, 5; λ: ±2i; −0.25±1.984i; −2 doble; −1, −4.`

**Qué debe comprenderse**

La transición entre centro, foco, respuesta crítica y nodo se explica mediante el cambio del espectro.

**Fidelidad**

β=0.5 es el valor de referencia del Cuaderno 7. simulador_masa_resorte.html cubre los cuatro casos (amortiguamiento hasta 5, rigidez 4); simulador_sistemas_lineales.html solo representa focos y centros y no se usa para este barrido.

## Escena 5 — Una parte real decide si la espiral entra o sale

**Narración**

Cuando aparecen autovalores complejos conjugados, la parte imaginaria describe la frecuencia de la rotación y la parte real determina si la amplitud crece o decrece. Si la parte real es negativa, las trayectorias espiralan hacia el equilibrio; si es positiva, se alejan. Si es cero, en el sistema lineal plano las órbitas son cerradas: un centro. Y si los dos autovalores son reales y de signos opuestos, el equilibrio es una silla: una dirección atrae y la otra repele. No basta con decir que hay números complejos: importa dónde se ubican en el plano complejo.

**Dirección visual**

Mostrar el plano complejo. Un par λ=α±iω se mueve horizontalmente al cambiar α y verticalmente al cambiar ω. Con α<0 la espiral entra; con α>0 sale; con α=0 se obtiene un centro. Añadir un panel con una silla (autovalores reales de signo opuesto, por ejemplo diag(1,−2)) usando el simulador de retratos de fase con determinante negativo. Incluir la matriz del Cuaderno 6, [[2,8],[−1,−2]], con λ=±2i, como ejemplo matemático separado del sistema mecánico.

**Formulación y datos en pantalla**

`λ=α±iω; silla: λ1<0<λ2 (det A<0), ejemplo diag(1,−2); Cuaderno 6: A=[[2,8],[−1,−2]], traza 0, det 4, λ=±2i.`

**Qué debe comprenderse**

La parte real y la parte imaginaria de los autovalores controlan, respectivamente, crecimiento o decaimiento y oscilación; autovalores reales de signo opuesto producen una silla.

**Fidelidad**

En el sistema lineal plano con λ=±iω, ω≠0, las órbitas son siempre elipses cerradas. La silla no aparece en el sistema masa–resorte con parámetros positivos; se muestra con otra matriz.

## Escena 6 — Un autovalor repetido no cuenta toda la historia

**Narración**

Si el mismo autovalor aparece dos veces, todavía debemos mirar cuántos vectores propios independientes tiene la matriz. Si tiene dos, la solución combina dos direcciones propias. Si solo tiene una, aparece un bloque de Jordan y la solución incorpora un factor tiempo multiplicando la exponencial. Ese término cambia la forma del transitorio; ignorarlo puede producir un retrato de fase equivocado.

**Dirección visual**

Comparar dos matrices con el mismo autovalor doble −2: una diagonalizable (−2I) y la del resorte crítico [[0,1],[−4,−4]]. En la segunda, animar la única dirección propia (−1,2) y la componente generalizada; aparece t e^{λt}. Con λ<0 todo decae, pero el transitorio es distinto.

**Formulación y datos en pantalla**

`−2I frente a [[0,1],[−4,−4]] ~ [[−2,1],[0,−2]]; autovector (−1,2); término t e^{−2t}.`

**Qué debe comprenderse**

La multiplicidad algebraica no garantiza una base de autovectores; la estructura de Jordan también importa.

**Fidelidad**

Para β=4 la matriz es defectiva: un solo autovector independiente, proporcional a (−1,2). Las dos matrices comparten espectro pero no estructura.

## Escena 7 — La fuerza externa separa transitorio y respuesta forzada

**Narración**

Cuando actúa una fuerza periódica, la solución tiene una parte homogénea que recoge las condiciones iniciales y una respuesta forzada por la entrada. Los autovalores describen el transitorio natural; la frecuencia de la fuerza determina cómo se alimenta el movimiento. Por eso un sistema amortiguado puede olvidar gradualmente su estado inicial y, al mismo tiempo, mantener una oscilación impuesta desde afuera. El retrato de fase ayuda a distinguir ambas etapas.

**Dirección visual**

Activar F0 cos(Ωt) en la sección 4 del Cuaderno 7 (m=1, k=4, β=0.5, F0=1, Ω=1.5). Mostrar primero el transitorio y luego la respuesta forzada de amplitud ≈0.525. No afirmar resonancia sin mostrar un barrido de Ω y la respuesta correspondiente. Las trayectorias en el plano x-v se comparan con la gráfica temporal.

**Formulación y datos en pantalla**

`m x″+βx′+kx=F0 cos(Ωt); amplitud estacionaria F0/√((k−mΩ²)²+(βΩ)²)≈0.525 para m=1, k=4, β=0.5, F0=1, Ω=1.5.`

**Qué debe comprenderse**

Los autovalores describen la parte libre; la entrada externa añade una respuesta particular.

**Fidelidad**

El forzamiento periódico solo está en la sección 4 del Cuaderno 7; ni simulador_masa_resorte.html ni simulador_sistemas_lineales.html tienen F0 ni Ω. El olvido del estado inicial exige que todos los autovalores tengan parte real negativa.

## Escena 8 — Leer el espectro permite anticipar el retrato

**Narración**

En la Entrega tres, en el Cuaderno siete y en los simuladores de retratos de fase y de masa y resorte variarás matrices, condiciones iniciales y parámetros mecánicos. En el Laboratorio dos elegirás el amortiguamiento de la suspensión de un automóvil leyendo sus valores propios. La predicción no debe empezar por adivinar la curva: primero se lee el espectro, después se construye el retrato de fase y finalmente se interpreta qué parte del movimiento representa el transitorio. La matriz convierte un conjunto de ecuaciones en una estructura que podemos analizar antes de simular.

**Dirección visual**

Cerrar con el flujo modelo → A → autovalores y autovectores → retrato de fase → interpretación física. Dejar en pantalla la matriz de la Entrega 3, [[0,1],[−4,−0.72]], sin resolver y preguntar qué tipo de retrato anticiparía el estudiante.

**Formulación y datos en pantalla**

`RA3; Entrega 3 (x″+0.72x′+4x=0); Cuaderno 7; simulador_retratos_fase_lineales.html; simulador_masa_resorte.html.`

**Qué debe comprenderse**

El espectro guía la interpretación cualitativa y la elección de condiciones iniciales que conviene explorar.

**Fidelidad**

El Laboratorio 2 elige el amortiguamiento de una suspensión de cuarto de vehículo con valores propios, sin forzamiento; el cierre remite a la Entrega 3, al Cuaderno 7 y a los simuladores que sí la permiten. La matriz final se deja sin clasificar a propósito.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. Los parámetros mecánicos (m=1, k=4 y β=0, 0.5, 4, 5) son los del Cuaderno 7 y se reproducen con el simulador de masa y resorte.

### Materiales y simuladores

El cierre remite a la Entrega 3, al Laboratorio 2 (suspensión de cuarto de vehículo), al Cuaderno 7 y a los simuladores. `simulador_masa_resorte.html` cubre el barrido de amortiguamiento (0 a 5) con rigidez 4, pero no tiene forzamiento; `simulador_retratos_fase_lineales.html` permite nodos, focos, centros y sillas mediante traza y determinante; `simulador_sistemas_lineales.html` solo admite A=[[a,−ω],[ω,a]] (focos y centros). El forzamiento F0 cos(Ωt) solo está en la sección 4 del Cuaderno 7.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 71 | 29 | 0:00 |
| 2 | 72 | 30 | 0:29 |
| 3 | 79 | 33 | 0:59 |
| 4 | 88 | 36 | 1:32 |
| 5 | 95 | 39 | 2:08 |
| 6 | 60 | 25 | 2:48 |
| 7 | 70 | 29 | 3:12 |
| 8 | 76 | 31 | 3:41 |
| Total | 611 | 253 | |
