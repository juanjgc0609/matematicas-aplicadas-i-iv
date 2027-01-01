# Ficha de episodio — V004

- **Título:** Interpolar: construir lo que falta entre los datos.
- **Unidad:** Matemáticas Aplicadas I — U1.
- **ID curricular:** `VID-MAI-U1-03` · **RA:** RA2.
- **Bloque:** polinomio de Lagrange, fenómeno de Runge, nodos Chebyshev-Lobatto, splines cúbicos not-a-knot, condiciones de borde, interpolación frente a ajuste y extrapolación.
- **Cuadernos:** Cuaderno 5 — Raíces de ecuaciones e interpolación
- **Laboratorio:** Laboratorio 1 — Un termómetro digital: de la resistencia a la temperatura (diseño de la tabla de interpolación, escena 10)
- **Entregas:** Entrega 2 — Funciones, error numérico, raíces e interpolación
- **Simuladores:** `simulador_interpolacion.html`
- **Narrativa:** tabla académica de siete datos; unicidad del polinomio de grado ≤6; Runge como descubrimiento; comparación cuantitativa de nodos; spline como familia diferente; sensibilidad a condición de borde; extrapolación.
- **Escenas:** 10.
- **Duración estimada:** 962 palabras habladas en 10 escenas; 6:38 de locución a 145 ppm y aproximadamente 7:10 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Datos:** tabla del Cuaderno 05, ejercicio académico sin unidades para y. Función de Runge como experimento sintético. El Laboratorio 1 diseña la tabla de interpolación lineal de un termómetro digital.
- **Cifras:** máximos muestreados en una malla de 200001 puntos; con 21 nodos, el error baja de ≈59.8223 (equi-espaciados) a ≈0.0177378 (Chebyshev-Lobatto), según `chebpts2` del cuaderno. No son cotas analíticas.
- **Límites:** `CubicSpline` usa `not-a-knot` por defecto; natural aparece solo como contraste. Diferencia entre interpolantes no es error verdadero. Extrapolación no tiene valores verdaderos conocidos en la tabla.
- **Estado:** guion de trabajo v1.6; pendiente de aprobación editorial. Sin voz ni animación producidas.

## Metadatos de producción

- **Resolución y cuadros por segundo:** 1920×1080, 30 fps.
- **Principio visual:** La tabla académica y la función de Runge sostienen el hilo. La sorpresa es que más nodos pueden empeorar; la elección de nodos y de familia modifica el resultado.
- **Duración:** se estima a partir del texto hablado (línea **Locución estimada** del guion); sin timestamps ni producción en esta fase.
- **Storyboard:** `storyboard.csv` (esquema común de 16 columnas, una fila por escena). La columna `provisional_start_145ppm` es provisional hasta disponer de marcas de tiempo por palabra de la locución real.
