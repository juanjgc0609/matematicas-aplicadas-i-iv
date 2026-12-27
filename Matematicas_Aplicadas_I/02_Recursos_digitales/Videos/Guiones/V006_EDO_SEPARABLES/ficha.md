# Ficha de episodio — V006

- **Título:** Enfriamiento: una regla de cambio y su trayectoria.
- **Unidad:** Matemáticas Aplicadas I — U3.
- **ID curricular:** `VID-MAI-U3-01` · **RA:** RA5.
- **Bloque:** EDO separable, equilibrio, condición inicial, solución exacta de enfriamiento, Euler, error absoluto/relativo, orden uno, estabilidad y ajuste/validación.
- **Cuadernos:** Cuaderno 07 — Error, convergencia y estabilidad (estabilidad de Euler); Cuaderno 19 — Teorema fundamental del cálculo (separación de variables y Euler); Cuaderno 20 — Calibración de modelos separables.
- **Laboratorio:** Laboratorio 3 — Acumulación, cuadratura y simulación de un proceso de enfriamiento.
- **Entregas:** Entrega 6 — Cuadratura, calibración y problemas de valor inicial; Entrega 7 — Integración y modelos con condición inicial.
- **Simuladores:** `simulador_edo_separable.html` (vaciado de un tanque con Euler y Heun).
- **Narrativa:** una extrapolación lineal absurda de la rapidez inicial motiva una ley dependiente del estado; el exceso `T−T_a` se mantiene como objeto persistente.
- **Escenas:** 9.
- **Duración estimada:** 1006 palabras habladas en 9 escenas; 6:56 de locución a 145 ppm y aproximadamente 7:30 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Laboratorio 3:** `T_a=22 °C`, `T_0=80 °C`, `k=.35` por unidad temporal no especificada, `t_f=12`. La rama de equilibrio `T(t)=T_a` se mantiene separada de la solución no estacionaria antes de dividir por `T−T_a`.
- **Euler:** los errores absolutos se comparan con el exceso final de ≈0.869743 °C; h=2 corresponde a ≈95 % de ese exceso. Los cocientes al partir h por la mitad son ≈1.53, 1.82 y 1.92, coherentes con orden global uno en este experimento.
- **Cuaderno 20:** datos sintéticos con `T_a=22`, `T_0=85`, `k=.32`, σ=.8, semilla 7; 5 puntos de ajuste y 3 posteriores de validación. Los valores estimados se redondean; no se presentan como mediciones reales ni validación experimental robusta.
- **Límite visual:** el modelo es de temperatura concentrada (un solo T); no dibujar gradientes espaciales como si provinieran de la EDO.
- **Estado:** guion de trabajo v1.6; pendiente de aprobación editorial. Sin voz ni animación producidas.

## Metadatos de producción

- **Resolución y cuadros por segundo:** 1920×1080, 30 fps.
- **Principio visual:** El exceso térmico T−Ta es el objeto persistente. La tangente inicial absurda motiva la EDO; Euler camina sobre el campo de pendientes y el ajuste final muestra identificabilidad y validación.
- **Duración:** se estima a partir del texto hablado (línea **Locución estimada** del guion); sin timestamps ni producción en esta fase.
- **Storyboard:** `storyboard.csv` (esquema común de 16 columnas, una fila por escena). La columna `provisional_start_145ppm` es provisional hasta disponer de marcas de tiempo por palabra de la locución real.
