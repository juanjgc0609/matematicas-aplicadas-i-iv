# V026 — Cuando una energía demuestra estabilidad y un parámetro la cambia

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U3  
**ID curricular:** `VID-MAIV-U3-02`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 15 (oscilador amortiguado, Lyapunov, LaSalle y Störmer–Verlet; SINDy como extensión); Cuaderno 12 y Cuaderno 13 (péndulo amortiguado)  
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración  
**Entregas:** Entrega 5 — Sistemas no lineales, poblaciones y energía (energía del péndulo); Entrega 6 — Lyapunov, bifurcaciones y rigidez (bifurcación de horquilla x′=μx−x³)  
**Simuladores:** `simulador_lyapunov_bifurcaciones.html`; `simulador_linealizacion.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 752 palabras; 5,19 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo podemos demostrar que un sistema se acerca a un equilibrio cuando mirar autovalores ya no basta, y qué ocurre cuando un parámetro cambia la estabilidad?

## Propósito didáctico

Conectar conservación y disipación de energía, funciones de Lyapunov y LaSalle con dos bifurcaciones distintas: la transcrítica (x′=rx−x²), desarrollada en el video, y la pitchfork o de horquilla de la Entrega 6 y el simulador (x′=μx−x³). Distinguir estabilidad, estabilidad asintótica, semiestabilidad y límites de la linealización.

## Escena 1 — La trayectoria cuenta una historia; la energía cuenta otra

**Narración**

Un péndulo oscila. Si no hay amortiguamiento, continúa moviéndose; si hay fricción, cada oscilación pierde amplitud. La trayectoria en el plano de fase muestra dónde pasa el estado. La energía permite responder otra pregunta: ¿se conserva, aumenta o disminuye a lo largo del movimiento? Esa función puede convertirse en una herramienta para demostrar estabilidad, incluso cuando no tenemos una solución explícita.

**Dirección visual**

Mostrar un péndulo simple y su plano (θ,ω) con θ(0)=1, ω(0)=0. Con c=0 la trayectoria se cierra; con c=0.25 la órbita se contrae. Al lado, una barra de energía: constante en el primer caso, decreciente en el segundo. No representar la disipación como una desaparición arbitraria de energía; vincularla con el término de amortiguamiento.

**Formulación y datos en pantalla**

`θ′=ω, ω′=−sinθ−cω; θ(0)=1, ω(0)=0; c=0 y c=0.25.`

**Qué debe comprenderse**

Una función energía puede revelar conservación o disipación a lo largo de las trayectorias.

**Fidelidad**

El péndulo y los valores c=0 y c=0.25 son los de la Entrega 5; el Cuaderno 15 desarrolla el oscilador lineal, no el péndulo. simulador_linealizacion.html permite variar c entre 0 y 0.8.

## Escena 2 — La derivada de la energía muestra el mecanismo

**Narración**

Para el péndulo amortiguado, definimos la energía como la suma de energía cinética y potencial. Al derivarla y sustituir las ecuaciones del movimiento, los términos conservativos se cancelan y queda menos ce por omega al cuadrado. Por eso la energía no aumenta. Si ce es cero, se conserva; si ce es positivo, disminuye o permanece momentáneamente constante cuando la velocidad angular es cero.

**Dirección visual**

Construir H=½ω²+1−cosθ. Derivar en pantalla paso a paso: Ḣ=ωω′+sinθ·θ′, sustituir y cancelar −ω sinθ+sinθ ω, quedando −cω². Mostrar que Ḣ≤0. Mantener el signo visible durante la cancelación.

**Formulación y datos en pantalla**

`H(θ,ω)=½ω²+1−cosθ; Ḣ=−cω²≤0.`

**Qué debe comprenderse**

La derivada a lo largo de las trayectorias es Ḣ=−cω²≤0.

**Fidelidad**

Cálculo simbólico verificado; es el que pide la Entrega 5. La igualdad Ḣ=0 en ω=0 es instantánea y no implica que el movimiento se detenga.

## Escena 3 — Una función de Lyapunov no necesita ser la energía física

**Narración**

La idea se generaliza. Una función de Lyapunov es una medida escalar que vale cero en el equilibrio, es positiva alrededor y no aumenta a lo largo de las soluciones. Si su derivada es estrictamente negativa fuera del equilibrio, obtenemos una conclusión fuerte de convergencia local. Si solo es no positiva, sabemos que la función no crece, pero todavía no podemos asegurar que el estado converja al equilibrio: podría moverse dentro del conjunto donde la derivada es cero.

**Dirección visual**

Cambiar el rótulo «energía» por «función candidata V». Mostrar superficies de nivel alrededor de un equilibrio. Animar un punto que desciende niveles; después mostrar una región plana donde V̇=0 y el punto podría seguir moviéndose. Diferenciar definida positiva, definida negativa y semidefinida.

**Formulación y datos en pantalla**

`V(0)=0, V(X)>0 para X≠0 en un entorno; V̇(X)≤0 ⇒ estabilidad; si V̇<0 para X≠0, estabilidad asintótica local.`

**Qué debe comprenderse**

V definida positiva y V̇≤0 dan estabilidad; para convergencia asintótica se requiere información adicional.

**Fidelidad**

Enunciado del teorema directo de Lyapunov tal como en el Cuaderno 15 (celda -004), con V de clase C¹ en un entorno del equilibrio. La conclusión es local.

## Escena 4 — LaSalle examina el conjunto donde la energía deja de bajar

**Narración**

El principio de invariancia de LaSalle permite avanzar cuando la derivada es solo semidefinida. Se identifica el conjunto donde la derivada de la función a lo largo de las trayectorias vale cero y se busca la mayor parte de ese conjunto que permanece allí bajo la dinámica. En el oscilador lineal amortiguado, que aproxima al péndulo para ángulos pequeños, esa derivada es cero cuando la velocidad vale cero. Pero si la posición no es cero, la aceleración vuelve a generar velocidad. El único conjunto invariante que queda es el equilibrio. Esa es la pieza que faltaba para concluir convergencia.

**Dirección visual**

Mostrar V̇=−c v² en el oscilador x′=v, v′=−x−cv (c=0.4, como en el Cuaderno 15). Resaltar la recta v=0; una partícula que está allí con x≠0 sale de la recta porque v′=−x. La mayor parte invariante queda solo en (0,0). Señalar que los conjuntos de nivel de V son círculos acotados. No aplicar sin comentario el mismo argumento al péndulo completo con múltiples equilibrios.

**Formulación y datos en pantalla**

`V=½(x²+v²), V̇=−c v²; conjunto invariante máximo en {V̇=0}: (0,0) para c>0; conjuntos de nivel de V acotados.`

**Qué debe comprenderse**

Si las trayectorias permanecen en un compacto positivamente invariante (por ejemplo, un conjunto de nivel acotado de V), LaSalle permite inferir convergencia al mayor conjunto invariante contenido en {V̇=0}.

**Fidelidad**

El oscilador del Cuaderno 15 es x′=v, v′=−ω²x−cv; aquí ω=1. Se anuncia el cambio de modelo respecto del péndulo. LaSalle requiere un conjunto compacto positivamente invariante.

## Escena 5 — Conservar energía no es lo mismo que calcularla sin error

**Narración**

En un sistema conservativo, la energía exacta permanece constante. Un integrador numérico genérico, como el método de Runge-Kutta de cuarto orden, erre ka cuatro, puede mostrar una deriva lenta cuando se simula durante mucho tiempo. En el cuaderno, con paso cero coma cinco y mil unidades de tiempo, la energía de erre ka cuatro cae de forma sostenida y pierde cerca de un tercio de su valor. Störmer-Verlet es un método simpléctico que respeta mejor la estructura geométrica del sistema hamiltoniano; no conserva exactamente la energía en cada paso, pero su error oscila y se mantiene acotado, con una amplitud de unas tres centésimas. Con pasos pequeños y horizontes cortos, erre ka cuatro puede ser más preciso: la ventaja del método simpléctico es de largo plazo.

**Dirección visual**

Reproducir la comparación del Cuaderno 15 para x′=v, v′=−x, con h=0.5 y T=1000 (2000 pasos). Graficar E−E0 y el retrato de fase para RK4 y Störmer–Verlet. RK4 desciende de forma monótona hasta ≈−0.17; Verlet oscila entre −0.031 y 0. No decir que Verlet conserva exactamente la energía. Inserto final: con h=0.1 y T=200 el error de RK4 (1.4e−5) es menor que el de Verlet (1.25e−3).

**Formulación y datos en pantalla**

`Oscilador x′=v, v′=−x; h=0.5; T=1000; E=½(x²+v²), E0=0.5; RK4: E−E0≈−0.17 (deriva monótona); Verlet: |E−E0|≤0.031 (acotado, ≈h²/8). Con h=0.1, T=200: RK4 1.4e−5, Verlet 1.25e−3.`

**Qué debe comprenderse**

Los integradores geométricos pueden preservar cualitativamente mejor la dinámica a largo plazo sin conservar exactamente la energía.

**Fidelidad**

Cifras de la celda -010 del Cuaderno 15, reejecutado con SciPy 1.18.1 y NumPy 2.5.3. Con pasos pequeños y horizontes cortos RK4 tiene menor error de energía; la ventaja de Verlet aparece con h=0.5 y T=1000.

## Escena 6 — Dos equilibrios se cruzan y cambian su estabilidad

**Narración**

Una bifurcación transcrítica ocurre cuando dos ramas de equilibrio se encuentran y, al cruzar un parámetro crítico, intercambian estabilidad. Para verlo usemos el modelo escalar equis prima igual a erre por equis menos equis al cuadrado. Sus equilibrios son cero y erre: no son dos líneas paralelas, sino dos ramas que se cruzan en el origen del diagrama de parámetro y estado. Si erre es negativo, cero es estable y erre es inestable; si erre es positivo, ocurre lo contrario.

**Dirección visual**

Construir el diagrama (r,x*) con r de −1.5 a 1.5 y las ramas x*=0 y x*=r cruzándose en (0,0). Usar línea continua para estable y discontinua para inestable; sombrear x<0 como no físico cuando la variable representa población. Indicar el signo de f′ en cada rama. No usar las ramas fijas x=0 y x=1 del modelo logístico rx(1−x).

**Formulación y datos en pantalla**

`x′=rx−x²=x(r−x); x*=0, x*=r; f′(0)=r, f′(r)=−r.`

**Qué debe comprenderse**

La transcrítica requiere dos ramas que se intersectan e intercambian su estabilidad.

**Fidelidad**

La Entrega 6 del estudiante no incluye este modelo; su versión docente lo trae como laboratorio complementario. El video lo desarrolla como ejemplo propio y lo distingue de la bifurcación de horquilla que sí trabaja el estudiante.

## Escena 7 — En el valor crítico la linealización no decide

**Narración**

En erre igual a cero queda equis prima igual a menos equis al cuadrado. La derivada del campo en el equilibrio vale cero, así que la linealización no decide. El equilibrio es no hiperbólico y, en toda la recta, semiestable: atrae desde equis positivo y repele desde equis negativo. Si equis representa una población, el dominio físico, equis mayor o igual que cero, debe decirse explícitamente.

**Dirección visual**

En r=0, cambiar al retrato de fase de x′=−x² sobre la recta: flechas hacia el origen desde la derecha y alejándose hacia la izquierda. Marcar f′(0)=0. No representar todo el eje como equilibrio. Sombrear x<0 como región no física cuando x es una población.

**Formulación y datos en pantalla**

`En r=0: x′=−x²; f′(0)=0 (no hiperbólico); semiestable en ℝ: atrae desde x>0, repele desde x<0.`

**Qué debe comprenderse**

En el punto crítico la estabilidad no se clasifica por linealización cuando la derivada es cero; hay que mirar el término no lineal.

**Fidelidad**

La semiestabilidad se refiere a la recta real completa; restringido a x≥0, el origen atrae. Es el caso que la versión docente de la Entrega 6 pide explicar.

## Escena 8 — Lyapunov certifica una rama; la Entrega muestra otra bifurcación

**Narración**

Para erre positivo, el equilibrio físicamente relevante equis igual a erre es estable. Tomemos la mitad del cuadrado de la distancia a ese equilibrio. Al derivarla sobre las trayectorias aparece menos equis multiplicado por el cuadrado de la diferencia entre equis y erre. Para todo equis positivo la función disminuye y solo deja de hacerlo en equis igual a erre: toda población positiva converge a erre. En la Entrega seis y en el simulador del curso trabajarás otra geometría, una bifurcación de horquilla, o pitchfork: equis prima igual a mu por equis menos equis al cubo. Su potencial tiene uno o dos mínimos según el signo de mu. Son dos bifurcaciones distintas; compararlas evita confundir sus diagramas.

**Dirección visual**

Primero, sobre la rama x*=r con r>0, mostrar V=½(x−r)² y derivar V̇=−x(x−r)²≤0; la conclusión vale en el dominio x>0. Después cambiar de modelo con un rótulo explícito: «Entrega 6 y simulador: horquilla (pitchfork)». Mostrar x′=μx−x³=−W′(x) y W(x)=x⁴/4−μx²/2. Para μ<0 hay un mínimo en cero; para μ>0 aparecen dos mínimos en ±√μ y el origen es un máximo local. En μ=0 el origen sigue siendo asintóticamente estable aunque no hiperbólico, pues W=x⁴/4 es definida positiva y Ẇ=−x⁶<0 para x≠0. Advertir en pantalla que el simulador rotula este potencial como V.

**Formulación y datos en pantalla**

`Transcrítica: V=½(x−r)², V̇=−x(x−r)²<0 para x>0, x≠r (r>0). Horquilla: x′=μx−x³=−W′(x); W=x⁴/4−μx²/2; Ẇ=−(μx−x³)²≤0; μ=0: W=x⁴/4, Ẇ=−x⁶.`

**Qué debe comprenderse**

Una función de Lyapunov certifica estabilidad bajo hipótesis explícitas; una bifurcación transcrítica y una de horquilla tienen geometrías distintas. El potencial del simulador, desplazado para valer cero en el mínimo correspondiente, es una función de Lyapunov local para cada equilibrio estable de su propio modelo (no para el origen cuando μ>0) y no sirve para el modelo transcrítico.

**Fidelidad**

Para μ>0, W tiene un máximo local en el origen, que es inestable aunque Ẇ≤0: W no es función de Lyapunov del origen. El modelo de horquilla es el de la Entrega 6 (μ=−1, 0, 1) y el del simulador, que llama V al potencial.

## Escena 9 — Estabilidad es una afirmación con hipótesis

**Narración**

Una gráfica puede sugerir estabilidad, una linealización puede clasificar un equilibrio hiperbólico y una función de Lyapunov puede dar una demostración. Pero cada herramienta tiene condiciones. La derivada semidefinida puede requerir LaSalle; una bifurcación no hiperbólica exige estudiar términos no lineales; y una simulación finita no demuestra estabilidad por sí sola. En la Entrega seis compararás evidencia computacional con argumentos de estabilidad.

**Dirección visual**

Montaje con tres capas: retrato de fase, espectro local y función de Lyapunov. Colocar debajo «observación numérica», «criterio local», «argumento de estabilidad». Cerrar con una pregunta que obligue a identificar qué hipótesis falta.

**Formulación y datos en pantalla**

`RA5; Cuaderno 15; Entrega 5; Entrega 6; simulador_lyapunov_bifurcaciones.html.`

**Qué debe comprenderse**

La conclusión de estabilidad debe indicar si es local o global, estable o asintótica y bajo qué hipótesis.

**Fidelidad**

La guía del Laboratorio 3 es una plantilla sin esta actividad; el cierre remite a la Entrega 6, que pide equilibrios, estabilidad y diagrama de la horquilla.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. La comparación de energía usa h=0.5 y T=1000, valores con los que la celda -010 del Cuaderno 15 muestra la deriva de RK4 frente al error acotado de Störmer–Verlet. La bifurcación transcrítica se desarrolla como ejemplo del video; la Entrega 6 del estudiante trabaja la bifurcación de horquilla, que el video presenta como segundo modelo.

### Materiales y simuladores

La guía del Laboratorio 3 es todavía una plantilla general; el cierre remite a la Entrega 6. El péndulo amortiguado procede de la Entrega 5 y de los Cuadernos 12 y 13; `simulador_linealizacion.html` lo reproduce con c entre 0 y 0.8. `simulador_lyapunov_bifurcaciones.html` implementa x′=μx−x³ y rotula el potencial como V; en el video se llama W para no confundirlo con la función V de la transcrítica.

### Notas de locución

Störmer–Verlet se pronuncia «shtérmer ferlé» y se escribe con guion simple en la narración. «Pitchfork» se glosa como bifurcación de horquilla. «RK4» se lee «erre ka cuatro» tras la primera mención del método de Runge-Kutta de cuarto orden.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 61 | 25 | 0:00 |
| 2 | 63 | 26 | 0:25 |
| 3 | 78 | 32 | 0:51 |
| 4 | 99 | 41 | 1:24 |
| 5 | 126 | 52 | 2:05 |
| 6 | 80 | 33 | 2:57 |
| 7 | 66 | 27 | 3:30 |
| 8 | 117 | 48 | 3:57 |
| 9 | 62 | 26 | 4:46 |
| Total | 752 | 311 | |
