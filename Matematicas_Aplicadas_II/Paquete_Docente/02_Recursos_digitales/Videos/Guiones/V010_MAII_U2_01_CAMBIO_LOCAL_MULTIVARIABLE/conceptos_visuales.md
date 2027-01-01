# Conceptos visuales — V010

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 1 — Una pequeña variación puede cambiar la salida

- **Estado inicial:** Superficie nueva f=x²+2y² con el punto (1,1) marcado; V009 aportó la forma de leerla.
- **Acción:** Se recupera una superficie suave con un punto marcado. Primero se mueve solo en x, luego solo en y, y finalmente en una dirección diagonal. Las pequeñas variaciones se dibujan como desplazamientos sobre el plano y cambios verticales sobre la superficie.
- **Cámara y composición:** Perspectiva fija (elevación 60°, azimut −50°) sobre la superficie en x,y∈[0,2]; sin giro mientras el punto se desplaza.
- **Técnica candidata:** Manim 3D (Surface y punto con desplazamientos)
- **Qué debe inferirse:** La pregunta cambia de qué valores toma la función a cuánto cambia cerca de una entrada.
- **Fidelidad:** Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.

### Escena 2 — Las derivadas parciales son cortes de la misma superficie

- **Estado inicial:** Punto fijo sobre la superficie, sin flechas de dirección.
- **Acción:** La superficie se ilumina en el punto (1,1). Una cortina vertical recorre la sección y=1 para mostrar ∂f/∂x; después otra fija x=1 para mostrar ∂f/∂y. Se comparan las pendientes en los dos cortes, manteniendo una escala compatible.
- **Cámara y composición:** Perspectiva fija; cada cortina vertical se ilumina por turno y un recuadro 2D muestra su curva con la recta de pendiente.
- **Técnica candidata:** Manim 3D con recuadros 2D de los cortes
- **Qué debe inferirse:** Cada parcial mide cambio en una dirección coordenada, con las demás entradas fijas.
- **Fidelidad:** Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.

### Escena 3 — El plano tangente reúne los dos cambios

- **Estado inicial:** Los dos cortes de la escena anterior permanecen marcados.
- **Acción:** Un plano tangente se construye en (1,1,3). La cámara se acerca al contacto: a gran escala el plano y la superficie se separan; en zoom local parecen coincidir. Se muestra un desplazamiento pequeño desde el punto y se comparan alturas exacta y aproximada.
- **Cámara y composición:** Acercamiento continuo de la cámara al punto (1,1,3) desde vista amplia hasta zoom local de radio 0.1.
- **Técnica candidata:** Manim 3D (Surface y plano tangente con zoom de cámara)
- **Qué debe inferirse:** El plano tangente es una sola regla lineal que combina variaciones en varias direcciones.
- **Fidelidad:** La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.

### Escena 4 — El gradiente responde dónde crece más rápido

- **Estado inicial:** El plano tangente y las curvas de nivel aparecen en sincronía.
- **Acción:** La vista cambia a curvas de nivel. Una flecha de gradiente emerge perpendicular al contorno; otra flecha opuesta apunta hacia descenso. Se comparan varias direcciones unitarias y se resalta la que tiene mayor producto con el gradiente.
- **Cámara y composición:** Vista cenital fija de los contornos en x,y∈[0,2]; una rosa de direcciones unitarias gira alrededor del punto.
- **Técnica candidata:** Manim 2D (contornos, Arrow y rosa de direcciones)
- **Qué debe inferirse:** El gradiente conecta geometría de contornos y tasa de cambio.
- **Fidelidad:** u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.

### Escena 5 — Tener parciales no basta para tener un buen plano

- **Estado inicial:** Las dos secciones anteriores quedan aisladas del plano tangente.
- **Acción:** Se muestra f(x,y)=xy/√(x²+y²), con f(0,0)=0: los dos cortes coordenados son rectas horizontales (pendiente 0), pero sobre la diagonal y=x la superficie forma un pliegue en V de altura |x|/√2 y el plano z=0 no la aproxima. Luego se muestra una superficie suave con plano tangente común. No usar una animación que sugiera que basta con evaluar dos cortes.
- **Cámara y composición:** Perspectiva fija con azimut a 45° para que la diagonal y=x quede de frente; después corte a una superficie suave con su plano tangente.
- **Técnica candidata:** Manim 3D (Surface con cortes y plano z=0 translúcido)
- **Qué debe inferirse:** Diferenciabilidad controla el error en todas las direcciones simultáneamente.
- **Fidelidad:** La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.

### Escena 6 — Cuando la salida tiene varias componentes, aparece el Jacobiano

- **Estado inicial:** La superficie escalar se sustituye por una aplicación con dos entradas y dos salidas.
- **Acción:** Dos controles de entrada mueven un punto en el plano; dos salidas aparecen en otro panel. Se colorea la influencia de cada entrada en cada salida y se forma una matriz 2×2. Un pequeño vecindario alrededor del punto se compara con su imagen aproximada por el Jacobiano.
- **Cámara y composición:** Dos paneles planos fijos, entrada a la izquierda y salida a la derecha; un vecindario pequeño se transporta de uno a otro.
- **Técnica candidata:** Manim 2D (dos NumberPlane y ApplyFunction local)
- **Qué debe inferirse:** El Jacobiano es la matriz de sensibilidad local de una aplicación vectorial.
- **Fidelidad:** El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.

### Escena 7 — Las derivadas también se encadenan

- **Estado inicial:** Dos cajas de transformación conectadas por una variable intermedia.
- **Acción:** Una entrada x genera dos variables intermedias u=x² y v=e^x; ambas entran luego a h(u,v)=u+2v. Se ilumina cada derivada local y las matrices Jacobianas se multiplican para obtener la derivada total.
- **Cámara y composición:** Plano fijo de un diagrama de flujo horizontal; las matrices se deslizan hasta formar el producto bajo el diagrama.
- **Técnica candidata:** Manim 2D (diagrama de bloques y producto de Matrix)
- **Qué debe inferirse:** La regla de la cadena compone sensibilidades locales mediante producto de Jacobianos.
- **Fidelidad:** El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.

### Escena 8 — La curvatura aparece en el Hessiano

- **Estado inicial:** El plano tangente de escenas 3–4.
- **Acción:** La superficie se observa desde el punto. Dos cortes perpendiculares muestran curvaturas distintas; una matriz simétrica aparece como resumen. La escena no clasifica aún un óptimo, solo anticipa que curvatura local cambia la estrategia.
- **Cámara y composición:** Perspectiva fija; dos cortes perpendiculares por (1,1) se iluminan por turno con sus parábolas.
- **Técnica candidata:** Manim 3D (Surface y cortes con curvaturas)
- **Qué debe inferirse:** El Hessiano aporta información de segundo orden que el gradiente no contiene.
- **Fidelidad:** Si f es de clase C² cerca del punto, el teorema de Schwarz garantiza f_xy=f_yx y el Hessiano es simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.

### Escena 9 — El Jacobiano también guía la búsqueda de una raíz

- **Estado inicial:** La matriz Jacobiana de la escena anterior permanece.
- **Acción:** Se dibuja la intersección de una circunferencia con una recta. El punto inicial genera dos residuos; el Jacobiano aproxima ambas curvas por sus tangentes y el sistema lineal determina un desplazamiento hacia una intersección. Se muestra el residuo decreciendo y se etiqueta el objetivo F(x)=0.
- **Cámara y composición:** Plano fijo en u∈[0,1.2], v∈[0,1]; las iteraciones avanzan hacia la intersección sin mover la cámara.
- **Técnica candidata:** Manim 2D (curvas, tangentes y puntos iterados)
- **Qué debe inferirse:** El Jacobiano convierte un problema no lineal local en una corrección lineal; el residuo indica qué tan satisfecha está la ecuación.
- **Fidelidad:** Cuaderno 8. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.

### Escena 10 — Los errores de medición también se transforman

- **Estado inicial:** La matriz Jacobiana y una caja de entradas.
- **Acción:** Una caja de entradas alrededor de (2, 3) pasa por la matriz J y se convierte en un paralelogramo en el plano de salidas. Encima se dibuja el borde exacto, levemente curvo, y un rectángulo punteado con la cota por componentes. Los vértices exactos se marcan con sus valores.
- **Cámara y composición:** Dos paneles fijos, entrada y salida; la caja viaja de uno a otro a través de la matriz J.
- **Técnica candidata:** Manim 2D (Polygon y ApplyMatrix, con el borde exacto como ParametricFunction)
- **Qué debe inferirse:** El Jacobiano conecta derivadas, sensibilidad y errores de medición, y señala qué medición conviene mejorar.
- **Fidelidad:** Propagación de primer orden de errores acotados, sin supuestos probabilísticos; la cota por componentes es más pesimista que el paralelogramo.

### Escena 11 — De la pendiente local a una decisión

- **Estado inicial:** El paralelogramo de salidas permanece tenue.
- **Acción:** Se reúnen en una sola superficie la curva de nivel, el gradiente, el plano tangente y el Hessiano en paneles sincronizados. La flecha de descenso se mantiene como puente a V011.
- **Cámara y composición:** Cuatro paneles fijos sincronizados; al final la cámara se acerca a la flecha de descenso.
- **Técnica candidata:** Manim 3D y 2D en paneles sincronizados
- **Qué debe inferirse:** V010 establece el lenguaje local que V011 utilizará para optimizar.
- **Fidelidad:** No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.
## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
