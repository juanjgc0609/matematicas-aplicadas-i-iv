# Ficha de episodio — V003

- **Título:** Encontrar una raíz: cómo decide una calculadora.
- **Unidad:** Matemáticas Aplicadas I — U1. La escena de Newton se presenta como adelanto de la Unidad 2, donde se formaliza la derivada.
- **ID curricular:** `VID-MAI-U1-02` · **RA:** RA2.
- **Bloque:** existencia y unicidad, bisección, punto fijo, Newton, secante y Brent.
- **Cuadernos:** Cuaderno 3 — Funciones, límites y continuidad (teorema del valor intermedio); Cuaderno 5 — Raíces de ecuaciones e interpolación; Cuaderno 7 — Aproximación local, polinomios de Taylor y método de Newton
- **Laboratorio:** Laboratorio 1 — Un termómetro digital: de la resistencia a la temperatura (inversión de la ecuación del termistor, escena 9)
- **Entregas:** Entrega 2 — Funciones, error numérico, raíces e interpolación; Entrega 3 — La derivada, la aproximación local y el método de Newton
- **Simuladores:** `simulador_raices.html`; `simulador_tangente_newton.html`
- **Narrativa:** pregunta cómo calcula una calculadora una raíz; utiliza `x³−x−1` como benchmark general, prueba la unicidad en `[1,2]` sin derivadas, muestra una reescritura de punto fijo convergente y otra divergente, enlaza Herón con Newton como adelanto de la Unidad 2 y muestra un fallo de Newton cuando `f'(x₀)=0`.
- **Escenas:** 9.
- **Duración estimada:** 952 palabras habladas en 9 escenas; 6:34 de locución a 145 ppm y aproximadamente 7:05 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Comparación:** en una ejecución documentada con SciPy 1.17.0 (conteos idénticos en 1.18.1) y `xtol=1e-10`, se reportan iteraciones y evaluaciones de función/derivada; el punto fijo se ejecuta con el script de verificación. No es un ranking universal.
- **Laboratorio 1:** invertir la ecuación de Steinhart–Hart de un termistor con bisección y Newton; el video solo plantea el problema.
- **Límites:** el cúbico tiene solución algebraica cerrada por Cardano; no decir que no se puede resolver por fórmulas. Las cuentas dependen de tolerancia e implementación. La transformación `g(x)` debe satisfacer condiciones de convergencia para que punto fijo funcione.
- **Estado:** guion de trabajo v1.6; pendiente de aprobación editorial. Sin voz ni animación producidas.

## Metadatos de producción

- **Resolución y cuadros por segundo:** 1920×1080, 30 fps.
- **Principio visual:** Una ecuación cúbica de referencia y una raíz son el caso persistente; los métodos se comparan por garantías, fallos y costo, no por ranking.
- **Duración:** se estima a partir del texto hablado (línea **Locución estimada** del guion); sin timestamps ni producción en esta fase.
- **Storyboard:** `storyboard.csv` (esquema común de 16 columnas, una fila por escena). La columna `provisional_start_145ppm` es provisional hasta disponer de marcas de tiempo por palabra de la locución real.
