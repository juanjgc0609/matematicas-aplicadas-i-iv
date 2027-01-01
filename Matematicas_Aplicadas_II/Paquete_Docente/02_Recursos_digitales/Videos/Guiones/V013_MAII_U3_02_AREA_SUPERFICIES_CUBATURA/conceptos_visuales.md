# Conceptos visuales — V013

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 1 — ¿Cuánta membrana lleva una cubierta curva?

- **Estado inicial:** Pantalla vacía con un cuadrado en el suelo.
- **Acción:** Vista aérea de la planta cuadrada, que se levanta hasta el paraboloide hiperbólico z=xy/20. Su sombra queda en el suelo. Una etiqueta «400 m²» se apoya en la sombra y un signo de pregunta en la superficie. Pausa de predicción de ~2 s tras «¿Alcanzan cuatrocientos metros cuadrados de tela?».
- **Cámara y composición:** Cámara 3D que gira despacio alrededor de la cubierta y termina en vista oblicua con la sombra visible.
- **Técnica candidata:** Manim 3D (Surface con sombra proyectada)
- **Qué debe inferirse:** El área de una superficie inclinada es mayor que la de su proyección; hay que medirla, no suponerla.
- **Fidelidad:** Cubierta del Cuaderno 12, §4. La respuesta numérica se da en la escena 5.

### Escena 2 — Dos parámetros para describir una superficie

- **Estado inicial:** La antena sin malla.
- **Acción:** La antena z=(x²+y²)/(4f) aparece con su malla de curvas de radio constante y de ángulo constante. Un punto recorre primero una curva radial y luego una circular, dejando las flechas r_ρ y r_θ. El producto cruz N aparece perpendicular, y un pequeño plano tangente se apoya en el punto.
- **Cámara y composición:** Cámara 3D fija en vista oblicua; acercamiento suave al punto cuando aparecen los vectores.
- **Técnica candidata:** Manim 3D (Surface con malla, Arrow3D y plano tangente)
- **Qué debe inferirse:** Una parametrización convierte la superficie en una región del plano de parámetros; el producto cruz da la dirección normal.
- **Fidelidad:** En el vértice ρ=0 el vector r_θ se anula: es un defecto de las coordenadas polares, no de la superficie.

### Escena 3 — El área es una suma de paralelogramos

- **Estado inicial:** El rectángulo de parámetros de la escena 2.
- **Acción:** El rectángulo de parámetros se divide en celdas; una celda se ilumina y su imagen sobre la antena se muestra como un paralelogramo tangente. Las celdas se multiplican y la suma se actualiza hasta estabilizarse en 7,72 m². Al lado, una esfera con su elemento de área R²senφ.
- **Cámara y composición:** Pantalla dividida: plano de parámetros a la izquierda y superficie a la derecha; al final la esfera ocupa un recuadro.
- **Técnica candidata:** Manim 2D y 3D sincronizados (NumberPlane, Surface y paralelogramos)
- **Qué debe inferirse:** El elemento de área dS=‖r_u×r_v‖du dv mide el estiramiento local de la parametrización.
- **Fidelidad:** Fórmula cerrada de la antena y valor numérico del Cuaderno 12, §2; el área no depende de la parametrización elegida.

### Escena 4 — Integrar sobre una superficie: el casco de un tanque

- **Estado inicial:** El casco sin color.
- **Acción:** El casco semiesférico aparece coloreado por espesor, claro en la cima y oscuro en el borde. Bandas de igual altura muestran que las del borde tienen más área. Dos barras comparan 1292 kg con 1184 kg. Un punto marca el centro de masa, que baja de 1,00 m a 0,92 m. Pausa de ~2 s tras «¿Por qué no coinciden?».
- **Cámara y composición:** Vista lateral fija del casco; el gráfico de barras entra por la derecha.
- **Técnica candidata:** Manim 3D (Surface con mapa de color) y BarChart
- **Qué debe inferirse:** Promediar el integrando no equivale a integrar: el peso del elemento de área cambia el resultado.
- **Fidelidad:** Casco del Cuaderno 12, §3. No es un tanque real; el espesor lineal en φ es un supuesto del ejemplo.

### Escena 5 — Cuando no hay primitiva: reglas de producto

- **Estado inicial:** La cubierta de la escena 1.
- **Acción:** La cubierta con nodos de Gauss, agrupados hacia los bordes, frente a la malla uniforme del trapecio. Una gráfica log-log del error contra el número de evaluaciones: la curva de Gauss cae en picada y la del trapecio baja con pendiente −1 en evaluaciones (un factor cuatro por cada duplicación de nodos por eje).
- **Cámara y composición:** Plano fijo: cubierta con nodos arriba y gráfica de errores abajo.
- **Técnica candidata:** Manim 2D y 3D (Surface con Dot3D y Axes logarítmicos)
- **Qué debe inferirse:** La regla de Gauss aprovecha la suavidad y converge mucho más rápido que el trapecio, que es de orden dos.
- **Fidelidad:** Errores respecto de una referencia calculada con dblquad y tolerancia 10⁻¹³, como en el Cuaderno 12, §4.

### Escena 6 — El precio de la dimensión

- **Estado inicial:** Los nodos de Gauss de la escena 5.
- **Acción:** Una cuadrícula de 4×4 puntos se extruye a un cubo de 4×4×4 y luego a una tabla simbólica de contadores para d=6 y d=10; no se intenta dibujar seis dimensiones. Los contadores crecen con una barra en escala logarítmica.
- **Cámara y composición:** Plano fijo; la cuadrícula gira levemente al convertirse en cubo.
- **Técnica candidata:** Manim 2D y 3D (VGroup de Dot3D y BarChart logarítmico)
- **Qué debe inferirse:** El costo de las reglas de producto crece exponencialmente con la dimensión.
- **Fidelidad:** No desarrollar métodos alternativos; basta con decir que hay otras técnicas fuera del alcance del curso.

### Escena 7 — Mirar el integrando antes de aumentar puntos

- **Estado inicial:** El cuadrado unitario con una esquina marcada.
- **Acción:** El cuadrado unidad con una superficie que se dispara en el origen. Nodos de Gauss cada vez más densos; el error se estanca alrededor de 10⁻⁴. Luego el cuadrado se parte en dos triángulos por la diagonal, aparecen r y θ, el factor r cancela 1/r y la gráfica se vuelve plana. Pausa de ~2 s tras «¿Bastará con aumentar los nodos?».
- **Cámara y composición:** Vista 3D oblicua de la superficie singular; al final, vista cenital del cuadrado partido.
- **Técnica candidata:** Manim 3D (Surface truncada) y Transform entre coordenadas
- **Qué debe inferirse:** Un cambio de variables bien elegido vale más que miles de nodos cuando el integrando es singular.
- **Fidelidad:** Ejemplo del Cuaderno 12, §4.2; la integral impropia converge, y solo se calcula numéricamente.

### Escena 8 — La cúpula bajo el sol

- **Estado inicial:** La superficie singular que se transforma en la cúpula.
- **Acción:** La cúpula semiesférica con un sol que baja del cenit hacia el horizonte. Los trozos se iluminan según n·s y los que dan la espalda quedan oscuros. Una curva traza la fracción (1+sen e)/2 contra la elevación, con puntos en 90°, 30° y 10°. Rótulo final: «Simulador de superficies y cubatura · Laboratorio 3: masa de un lote cilíndrico».
- **Cámara y composición:** Cámara 3D fija en vista oblicua; el sol se mueve por un arco; la curva entra a la derecha.
- **Técnica candidata:** Manim 3D (Surface con sombreado por n·s) y Axes
- **Qué debe inferirse:** Una integral de superficie suma una cantidad que depende de la orientación de cada trozo.
- **Fidelidad:** Radiación directa únicamente, sin difusa ni sombras; la fórmula (1+sen e)/2 es la del Cuaderno 12, §5 y se verifica numéricamente allí.

## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
