# Conceptos visuales — V023 — El movimiento completo está escondido en una matriz

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — Una masa no tiene una sola variable de estado
- **Ancla de voz:** Una masa unida a un resorte se desplaza, se detiene, cruza el equilibrio y quizá vuelve a pasar por él.
- **Entrada de la acción visual:** «Necesitamos también su velocidad»
- **Idea visual:** Mostrar la masa y el resorte del Cuaderno 10 (m=1, k=4). La masa pasa por x=0 dos veces: en una va a la derecha y en otra a la izquierda. Congelar ambos instantes y revelar velocidades distintas. Ejes x(t) y v(t) como dos componentes del estado y, al final, el punto (x,v) en el plano de fase.
- **Inferencia matemática:** Para describir el movimiento de segundo orden como sistema de primer orden se necesitan posición y velocidad.
- **Datos/fórmulas:** Estado X=(x,v); m x″+βx′+kx=0.

## S02 — Newton convierte las fuerzas en una ley de estado
- **Ancla de voz:** La fuerza del resorte apunta en sentido contrario al desplazamiento y la fuerza de amortiguamiento se opone a la velocidad.
- **Entrada de la acción visual:** «Con la segunda ley de Newton»
- **Idea visual:** Dibujar las fuerzas del resorte −kx, del amortiguador −βv y, si se activa, la fuerza externa. Transformar m x″+βx′+kx=F(t) en X′=AX+g(t), con X=(x,v). Mantener cada signo junto a su fuerza y el parámetro m como divisor de la aceleración.
- **Inferencia matemática:** La forma matricial no cambia la dinámica; organiza el acoplamiento entre variables de estado.
- **Datos/fórmulas:** A=[[0,1],[−k/m,−β/m]]; g(t)=(0,F(t)/m).

## S03 — Los autovalores son las tasas naturales del sistema
- **Ancla de voz:** Si retiramos la fuerza externa, el sistema se escribe así: la derivada del estado es igual a la matriz A por el estado.
- **Entrada de la acción visual:** «un vector propio conserva su dirección»
- **Idea visual:** Mostrar un vector en dirección propia que se estira o contrae sin cambiar de orientación. Después superponer dos modos. Introducir e^{λt} y Av=λv y luego el polinomio característico de A. No tratar un autovalor como si fuera por sí mismo una trayectoria completa.
- **Inferencia matemática:** Los modos propios explican la dinámica lineal homogénea y la solución combina sus contribuciones.
- **Datos/fórmulas:** X′=AX; modo X(t)=v e^{λt} con Av=λv; det(A−λI)=0; solución general según la estructura espectral.

## S04 — Un mismo resorte puede ser centro, foco o nodo
- **Ancla de voz:** En el modelo del cuaderno, la masa vale uno y la constante del resorte vale cuatro.
- **Entrada de la acción visual:** «Sin amortiguamiento, la energía no»
- **Idea visual:** Mantener la misma masa y resorte; variar β por los valores 0, 0.5, 4 y 5 con el simulador de masa y resorte (amortiguamiento c=β). Mostrar: β=0, autovalores ±2i y órbitas cerradas; β=0.5, λ=−0.25±1.984i y espiral entrante; β=4, raíz doble −2 y caso crítico (matriz defectiva, bloque de Jordan); β=5, autovalores −1 y −4, nodo estable. Las unidades son las del modelo del cuaderno; los valores se presentan como escenarios del simulador, no como mediciones.
- **Inferencia matemática:** La transición entre centro, foco, respuesta crítica y nodo se explica mediante el cambio del espectro.
- **Datos/fórmulas:** m=1, k=4; β=0, 0.5, 4, 5; λ: ±2i; −0.25±1.984i; −2 doble; −1, −4.

## S05 — Una parte real decide si la espiral entra o sale
- **Ancla de voz:** Cuando aparecen autovalores complejos conjugados, la parte imaginaria describe la frecuencia de la rotación y la parte real determina si la amplitud crece o decrece.
- **Entrada de la acción visual:** «la parte real determina si»
- **Idea visual:** Mostrar el plano complejo. Un par λ=α±iω se mueve horizontalmente al cambiar α y verticalmente al cambiar ω. Con α<0 la espiral entra; con α>0 sale; con α=0 se obtiene un centro. Añadir un panel con una silla (autovalores reales de signo opuesto, por ejemplo diag(1,−2)) usando el simulador de retratos de fase con determinante negativo. Incluir la matriz del Cuaderno 07, [[2,8],[−1,−2]], con λ=±2i, como ejemplo matemático separado del sistema mecánico.
- **Inferencia matemática:** La parte real y la parte imaginaria de los autovalores controlan, respectivamente, crecimiento o decaimiento y oscilación; autovalores reales de signo opuesto producen una silla.
- **Datos/fórmulas:** λ=α±iω; silla: λ1<0<λ2 (det A<0), ejemplo diag(1,−2); Cuaderno 07: A=[[2,8],[−1,−2]], traza 0, det 4, λ=±2i.

## S06 — Un autovalor repetido no cuenta toda la historia
- **Ancla de voz:** Si el mismo autovalor aparece dos veces, todavía debemos mirar cuántos vectores propios independientes tiene la matriz.
- **Entrada de la acción visual:** «aparece un bloque de Jordan»
- **Idea visual:** Comparar dos matrices con el mismo autovalor doble −2: una diagonalizable (−2I) y la del resorte crítico [[0,1],[−4,−4]]. En la segunda, animar la única dirección propia (−1,2) y la componente generalizada; aparece t e^{λt}. Con λ<0 todo decae, pero el transitorio es distinto.
- **Inferencia matemática:** La multiplicidad algebraica no garantiza una base de autovectores; la estructura de Jordan también importa.
- **Datos/fórmulas:** −2I frente a [[0,1],[−4,−4]] ~ [[−2,1],[0,−2]]; autovector (−1,2); término t e^{−2t}.

## S07 — La fuerza externa separa transitorio y respuesta forzada
- **Ancla de voz:** Cuando actúa una fuerza periódica, la solución tiene una parte homogénea que recoge las condiciones iniciales y una respuesta forzada por la entrada.
- **Entrada de la acción visual:** «Cuando actúa una fuerza periódica»
- **Idea visual:** Activar F0 cos(Ωt) en la celda interactiva del Cuaderno 10 (m=1, k=4, β=0.5, F0=1, Ω=1.5). Mostrar primero el transitorio y luego la respuesta forzada de amplitud ≈0.525. No afirmar resonancia sin mostrar un barrido de Ω y la respuesta correspondiente. Las trayectorias en el plano x-v se comparan con la gráfica temporal.
- **Inferencia matemática:** Los autovalores describen la parte libre; la entrada externa añade una respuesta particular.
- **Datos/fórmulas:** m x″+βx′+kx=F0 cos(Ωt); amplitud estacionaria F0/√((k−mΩ²)²+(βΩ)²)≈0.525 para m=1, k=4, β=0.5, F0=1, Ω=1.5.

## S08 — Leer el espectro permite anticipar el retrato
- **Ancla de voz:** En la Entrega tres, en el Cuaderno diez y en los simuladores de retratos de fase y de masa y resorte variarás matrices, condiciones iniciales y parámetros mecánicos.
- **Entrada de la acción visual:** «primero se lee el espectro»
- **Idea visual:** Cerrar con el flujo modelo → A → autovalores y autovectores → retrato de fase → interpretación física. Dejar en pantalla la matriz de la Entrega 3, [[0,1],[−4,−0.72]], sin resolver y preguntar qué tipo de retrato anticiparía el estudiante.
- **Inferencia matemática:** El espectro guía la interpretación cualitativa y la elección de condiciones iniciales que conviene explorar.
- **Datos/fórmulas:** RA3; Entrega 3 (x″+0.72x′+4x=0); Cuaderno 10; simulador_retratos_fase_lineales.html; simulador_masa_resorte.html.
