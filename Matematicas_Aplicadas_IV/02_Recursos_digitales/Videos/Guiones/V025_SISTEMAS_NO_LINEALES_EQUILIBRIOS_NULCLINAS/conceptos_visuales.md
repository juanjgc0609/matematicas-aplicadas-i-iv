# Conceptos visuales — V025 — Los puntos donde nada cambia no cuentan toda la historia

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — Dos poblaciones cambian al interactuar
- **Ancla de voz:** Imaginemos una población de presas y otra de depredadores.
- **Entrada de la acción visual:** «Ninguna de las dos poblaciones evoluciona»
- **Idea visual:** Mostrar dos poblaciones como contadores que crecen y decrecen. Cuando una cambia, la otra reacciona con retraso. Introducir R(t) y F(t) sin poner aún las ecuaciones. Pregunta: «¿en qué combinación dejarían de cambiar ambas al mismo tiempo?»
- **Inferencia matemática:** La interacción acopla las tasas: cada derivada depende del estado de ambas poblaciones.
- **Datos/fórmulas:** R(t): presas; F(t): depredadores; sistema autónomo.

## S02 — El campo vectorial describe todas las direcciones posibles
- **Ancla de voz:** En cada estado, es decir, para cada par de valores de presas y depredadores, el modelo asigna un vector de velocidades: cuánto cambia la presa y cuánto cambia el depredador en ese instante.
- **Entrada de la acción visual:** «el modelo asigna un vector»
- **Idea visual:** Construir el plano de fase con R horizontal (0 a 1000) y F vertical (0 a 10 000). Colocar flechas calculadas desde el sistema; después trazar algunas curvas que sigan el campo. Diferenciar el vector local de la trayectoria global. Mantener la escala y la región física R,F≥0. Usar G para el campo, porque F ya nombra a los depredadores.
- **Inferencia matemática:** El campo asigna una velocidad instantánea a cada estado; las trayectorias integran ese campo en el tiempo.
- **Datos/fórmulas:** X′=G(X), X=(R,F); G(R,F)=(0.1R−0.00002RF, 0.0001RF−0.04F).

## S03 — Las nulclinas separan dónde sube y dónde baja cada población
- **Ancla de voz:** Para el modelo clásico del cuaderno, la tasa de las presas se anula cuando no hay presas o cuando hay cinco mil depredadores.
- **Entrada de la acción visual:** «Esas curvas se llaman nulclinas»
- **Idea visual:** Escribir el modelo y factorizar R′=R(0.1−0.00002F), F′=F(0.0001R−0.04). Dibujar las nulclinas R=0, F=5000, F=0 y R=400. En cada región, colocar flechas con los signos de R′ y F′: abajo a la izquierda (R′>0, F′<0), abajo a la derecha (R′>0, F′>0), arriba a la derecha (R′<0, F′>0), arriba a la izquierda (R′<0, F′<0). Evitar convertir una nulclina en una solución.
- **Inferencia matemática:** Una nulclina anula una componente de la velocidad; un equilibrio requiere que ambas componentes sean cero.
- **Datos/fórmulas:** R′=0: R=0 o F=5000; F′=0: F=0 o R=400; signos por región: (R<400,F<5000): R′>0, F′<0; (R>400,F<5000): R′>0, F′>0; (R>400,F>5000): R′<0, F′>0; (R<400,F>5000): R′<0, F′<0.

## S04 — Los equilibrios son intersecciones simultáneas
- **Ancla de voz:** Un equilibrio aparece donde ambas tasas se anulan a la vez.
- **Entrada de la acción visual:** «Un equilibrio aparece donde ambas»
- **Idea visual:** Iluminar las intersecciones de ambas familias de nulclinas: (0,0) y (400,5000). En el segundo, colocar una burbuja «R′=0 y F′=0». Mostrar la región de signos alrededor y una trayectoria cercana que gira en sentido antihorario.
- **Inferencia matemática:** Equilibrio significa G(X*)=0; no significa que el sistema esté ausente de actividad en todo el entorno.
- **Datos/fórmulas:** (R*,F*)=(0,0) y (400,5000); G(X*)=0.

## S05 — La Jacobiana aproxima el campo cerca del equilibrio
- **Ancla de voz:** La matriz de derivadas parciales del campo se llama Jacobiana.
- **Entrada de la acción visual:** «sus autovalores son puramente imaginarios»
- **Idea visual:** Acercar la cámara al equilibrio (400,5000). Dibujar pequeñas flechas del campo real y de su aproximación lineal; cuanto más lejos, más difieren. Mostrar la Jacobiana [[0,−0.008],[0.5,0]] y los autovalores ±0.0632456i. Etiquetar «linealización local; no es conclusión global automática».
- **Inferencia matemática:** La Jacobiana describe el comportamiento de primer orden cerca del equilibrio; los casos no hiperbólicos exigen cuidado.
- **Datos/fórmulas:** J(400,5000)=[[0,−0.008],[0.5,0]]; λ=±i√0.004≈±0.0632456i; período lineal 2π/√0.004≈99.35.

## S06 — Aquí existe una cantidad que permanece constante
- **Ancla de voz:** En el modelo clásico de Lotka-Volterra existe una función de las dos poblaciones que se conserva a lo largo de las soluciones.
- **Entrada de la acción visual:** «Sus curvas de nivel rodean el»
- **Idea visual:** Mostrar la función invariante del modelo y sus curvas de nivel alrededor del punto de coexistencia. Una partícula recorre una curva cerrada y vuelve al mismo estado (período ≈99.4 para órbitas pequeñas). No interpretar el centro como atractor: las órbitas no convergen hacia el equilibrio. Añadir el rótulo «modelo ideal de Lotka–Volterra».
- **Inferencia matemática:** La cantidad conservada ofrece información que la linealización sola no proporciona.
- **Datos/fórmulas:** R′=αR−βRF, F′=δRF−γF con α=0.1, β=0.00002, δ=0.0001, γ=0.04; H=δR−γ ln R+βF−α ln F constante para R,F>0.

## S07 — Local no significa global
- **Ancla de voz:** La linealización responde cómo se comportan las trayectorias suficientemente cerca de un equilibrio hiperbólico.
- **Entrada de la acción visual:** «No determina por sí sola»
- **Idea visual:** Comparar el acercamiento local alrededor del equilibrio con el plano completo. Dibujar una trayectoria cercana y otra que parte lejos; mostrar que la aproximación lineal pierde fidelidad al alejarse. Para los fenómenos globales (separatrices, varios equilibrios) usar como ilustración el modelo de competencia del Cuaderno 14, rotulado «otro sistema». Rótulos «local», «global», «dominio físico» y «supuestos del modelo».
- **Inferencia matemática:** La linealización es una herramienta local; no sustituye el análisis global ni la validación del modelo.
- **Datos/fórmulas:** Cuaderno 13: teorema de linealización aplicable bajo hipótesis de hiperbolicidad; en Lotka–Volterra el primer cuadrante es invariante.

## S08 — Explorar un sistema exige mirar más de una gráfica
- **Ancla de voz:** En el simulador de sistemas no lineales y en el Cuaderno catorce podrás cambiar condiciones iniciales y parámetros y observar cómo se mueven las nulclinas, los equilibrios y las trayectorias.
- **Entrada de la acción visual:** «El simulador usa otros parámetros»
- **Idea visual:** Montaje de tres vistas sincronizadas: R(t), F(t), retrato de fase y nulclinas, con captura del simulador de sistemas no lineales (equilibrio de coexistencia en (γ/δ, α/β)=(20,10) con sus valores por defecto). Cambiar un parámetro y mostrar qué cambia y qué permanece. Cierre con la pregunta «¿qué puedes concluir del equilibrio y desde qué región de estados?»
- **Inferencia matemática:** La exploración útil combina modelo, nulclinas, retrato de fase, condiciones iniciales y límites.
- **Datos/fórmulas:** RA4; Cuaderno 14; Entrega 4 y Entrega 5; simulador_no_lineal.html (α=1, β=0.1, δ=0.075, γ=1.5; equilibrio (20,10)); simulador_modelos_poblacionales.html.
