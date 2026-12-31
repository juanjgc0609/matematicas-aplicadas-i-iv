# Conceptos visuales — V026 — Cuando una energía demuestra estabilidad y un parámetro la cambia

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — La trayectoria cuenta una historia; la energía cuenta otra
- **Ancla de voz:** Un péndulo oscila.
- **Entrada de la acción visual:** «La energía permite responder otra»
- **Idea visual:** Mostrar un péndulo simple y su plano (θ,ω) con θ(0)=1, ω(0)=0. Con c=0 la trayectoria se cierra; con c=0.25 la órbita se contrae. Al lado, una barra de energía: constante en el primer caso, decreciente en el segundo. No representar la disipación como una desaparición arbitraria de energía; vincularla con el término de amortiguamiento.
- **Inferencia matemática:** Una función energía puede revelar conservación o disipación a lo largo de las trayectorias.
- **Datos/fórmulas:** θ′=ω, ω′=−sinθ−cω; θ(0)=1, ω(0)=0; c=0 y c=0.25.

## S02 — La derivada de la energía muestra el mecanismo
- **Ancla de voz:** Para el péndulo amortiguado, definimos la energía como la suma de energía cinética y potencial.
- **Entrada de la acción visual:** «los términos conservativos se cancelan»
- **Idea visual:** Construir H=½ω²+1−cosθ. Derivar en pantalla paso a paso: Ḣ=ωω′+sinθ·θ′, sustituir y cancelar −ω sinθ+sinθ ω, quedando −cω². Mostrar que Ḣ≤0. Mantener el signo visible durante la cancelación.
- **Inferencia matemática:** La derivada a lo largo de las trayectorias es Ḣ=−cω²≤0.
- **Datos/fórmulas:** H(θ,ω)=½ω²+1−cosθ; Ḣ=−cω²≤0.

## S03 — Una función de Lyapunov no necesita ser la energía física
- **Ancla de voz:** La idea se generaliza.
- **Entrada de la acción visual:** «Una función de Lyapunov es una»
- **Idea visual:** Cambiar el rótulo «energía» por «función candidata V». Mostrar superficies de nivel alrededor de un equilibrio. Animar un punto que desciende niveles; después mostrar una región plana donde V̇=0 y el punto podría seguir moviéndose. Diferenciar definida positiva, definida negativa y semidefinida.
- **Inferencia matemática:** V definida positiva y V̇≤0 dan estabilidad; para convergencia asintótica se requiere información adicional.
- **Datos/fórmulas:** V(0)=0, V(X)>0 para X≠0 en un entorno; V̇(X)≤0 ⇒ estabilidad; si V̇<0 para X≠0, estabilidad asintótica local.

## S04 — LaSalle examina el conjunto donde la energía deja de bajar
- **Ancla de voz:** El principio de invariancia de LaSalle permite avanzar cuando la derivada es solo semidefinida.
- **Entrada de la acción visual:** «Se identifica el conjunto donde la»
- **Idea visual:** Mostrar V̇=−c v² en el oscilador x′=v, v′=−x−cv (c=0.4, como en el Cuaderno 11). Resaltar la recta v=0; una partícula que está allí con x≠0 sale de la recta porque v′=−x. La mayor parte invariante queda solo en (0,0). Señalar que los conjuntos de nivel de V son círculos acotados. No aplicar sin comentario el mismo argumento al péndulo completo con múltiples equilibrios.
- **Inferencia matemática:** Si las trayectorias permanecen en un compacto positivamente invariante (por ejemplo, un conjunto de nivel acotado de V), LaSalle permite inferir convergencia al mayor conjunto invariante contenido en {V̇=0}.
- **Datos/fórmulas:** V=½(x²+v²), V̇=−c v²; conjunto invariante máximo en {V̇=0}: (0,0) para c>0; conjuntos de nivel de V acotados.

## S05 — Conservar energía no es lo mismo que calcularla sin error
- **Ancla de voz:** En un sistema conservativo, la energía exacta permanece constante.
- **Entrada de la acción visual:** «la energía de erre ka cuatro»
- **Idea visual:** Reproducir la comparación del Cuaderno 11 para x′=v, v′=−x, con h=0.5 y T=1000 (2000 pasos). Graficar E−E0 y el retrato de fase para RK4 y Störmer–Verlet. RK4 desciende de forma monótona hasta ≈−0.17; Verlet oscila entre −0.031 y 0. No decir que Verlet conserva exactamente la energía. Inserto final: con h=0.1 y T=200 el error de RK4 (1.4e−5) es menor que el de Verlet (1.25e−3).
- **Inferencia matemática:** Los integradores geométricos pueden preservar cualitativamente mejor la dinámica a largo plazo sin conservar exactamente la energía.
- **Datos/fórmulas:** Oscilador x′=v, v′=−x; h=0.5; T=1000; E=½(x²+v²), E0=0.5; RK4: E−E0≈−0.17 (deriva monótona); Verlet: |E−E0|≤0.031 (acotado, ≈h²/8). Con h=0.1, T=200: RK4 1.4e−5, Verlet 1.25e−3.

## S06 — Dos equilibrios se cruzan y cambian su estabilidad
- **Ancla de voz:** Una bifurcación transcrítica ocurre cuando dos ramas de equilibrio se encuentran y, al cruzar un parámetro crítico, intercambian estabilidad.
- **Entrada de la acción visual:** «dos ramas que se cruzan en»
- **Idea visual:** Construir el diagrama (r,x*) con r de −1.5 a 1.5 y las ramas x*=0 y x*=r cruzándose en (0,0). Usar línea continua para estable y discontinua para inestable; sombrear x<0 como no físico cuando la variable representa población. Indicar el signo de f′ en cada rama. No usar las ramas fijas x=0 y x=1 del modelo logístico rx(1−x).
- **Inferencia matemática:** La transcrítica requiere dos ramas que se intersectan e intercambian su estabilidad.
- **Datos/fórmulas:** x′=rx−x²=x(r−x); x*=0, x*=r; f′(0)=r, f′(r)=−r.

## S07 — En el valor crítico la linealización no decide
- **Ancla de voz:** En erre igual a cero queda equis prima igual a menos equis al cuadrado.
- **Entrada de la acción visual:** «así que la linealización no decide»
- **Idea visual:** En r=0, cambiar al retrato de fase de x′=−x² sobre la recta: flechas hacia el origen desde la derecha y alejándose hacia la izquierda. Marcar f′(0)=0. No representar todo el eje como equilibrio. Sombrear x<0 como región no física cuando x es una población.
- **Inferencia matemática:** En el punto crítico la estabilidad no se clasifica por linealización cuando la derivada es cero; hay que mirar el término no lineal.
- **Datos/fórmulas:** En r=0: x′=−x²; f′(0)=0 (no hiperbólico); semiestable en ℝ: atrae desde x>0, repele desde x<0.

## S08 — Lyapunov certifica una rama; la Entrega muestra otra bifurcación
- **Ancla de voz:** Para erre positivo, el equilibrio físicamente relevante equis igual a erre es estable.
- **Entrada de la acción visual:** «otra geometría, una bifurcación de horquilla»
- **Idea visual:** Primero, sobre la rama x*=r con r>0, mostrar V=½(x−r)² y derivar V̇=−x(x−r)²≤0; la conclusión vale en el dominio x>0. Después cambiar de modelo con un rótulo explícito: «Entrega 6 y simulador: horquilla (pitchfork)». Mostrar x′=μx−x³=−W′(x) y W(x)=x⁴/4−μx²/2. Para μ<0 hay un mínimo en cero; para μ>0 aparecen dos mínimos en ±√μ y el origen es un máximo local. En μ=0 el origen sigue siendo asintóticamente estable aunque no hiperbólico, pues W=x⁴/4 es definida positiva y Ẇ=−x⁶<0 para x≠0. Advertir en pantalla que el simulador rotula este potencial como V.
- **Inferencia matemática:** Una función de Lyapunov certifica estabilidad bajo hipótesis explícitas; una bifurcación transcrítica y una de horquilla tienen geometrías distintas. El potencial del simulador, desplazado para valer cero en el mínimo correspondiente, es una función de Lyapunov local para cada equilibrio estable de su propio modelo (no para el origen cuando μ>0) y no sirve para el modelo transcrítico.
- **Datos/fórmulas:** Transcrítica: V=½(x−r)², V̇=−x(x−r)²<0 para x>0, x≠r (r>0). Horquilla: x′=μx−x³=−W′(x); W=x⁴/4−μx²/2; Ẇ=−(μx−x³)²≤0; μ=0: W=x⁴/4, Ẇ=−x⁶.

## S09 — Estabilidad es una afirmación con hipótesis
- **Ancla de voz:** Una gráfica puede sugerir estabilidad, una linealización puede clasificar un equilibrio hiperbólico y una función de Lyapunov puede dar una demostración.
- **Entrada de la acción visual:** «Pero cada herramienta tiene condiciones»
- **Idea visual:** Montaje con tres capas: retrato de fase, espectro local y función de Lyapunov. Colocar debajo «observación numérica», «criterio local», «argumento de estabilidad». Cerrar con una pregunta que obligue a identificar qué hipótesis falta.
- **Inferencia matemática:** La conclusión de estabilidad debe indicar si es local o global, estable o asintótica y bajo qué hipótesis.
- **Datos/fórmulas:** RA5; Cuaderno 11; Entrega 5; Entrega 6; simulador_lyapunov_bifurcaciones.html.
