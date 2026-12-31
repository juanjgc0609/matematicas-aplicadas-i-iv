# Ficha de episodio — V005

- **Título:** El mejor punto: encontrar un mínimo bajo restricciones.
- **Unidad:** Matemáticas Aplicadas I — U2.
- **ID curricular:** `VID-MAI-U2-02` · **RA:** RA3.
- **Bloque:** función objetivo en una variable, derivada, tangentes marginales, convexidad, restricciones activas, búsqueda acotada y descenso de gradiente.
- **Cuadernos:** Cuaderno 9 — Optimización en una variable.
- **Laboratorio:** Laboratorio 2 — ¿Cuándo cosechar un bosque? (aplica la misma condición de primer orden; el episodio usa un caso propio de bombeo).
- **Entregas:** Entrega 4 — Diferenciación numérica y optimización en una variable; Entrega 5 — Derivadas, aproximación y optimización.
- **Simuladores:** `simulador_optimizacion_1d.html`; `simulador_seccion_dorada.html`.
- **Aplicación:** el episodio plantea el bombeo para procesar un volumen fijo, como caso propio. El modelo idealizado es `J(q)=a q²+b/q`, con `a=.4`, `b=50`, `q∈[1,10]`; no representa una planta calibrada y no tiene unidades físicas especificadas.
- **Narrativa:** predicción numérica entre extremos y punto medio; dos componentes opuestos; demostración de que se igualan pendientes, no costos; activación de la restricción con `b=900` como escenario diagnóstico externo al caso base.
- **Escenas:** 9.
- **Duración estimada:** 857 palabras habladas en 9 escenas; 5:55 de locución a 145 ppm y aproximadamente 6:23 con una reserva editorial del 8 % para pausas. Es estimación de lectura, no timestamp ni duración de montaje.
- **Resultados:** `q*≈3.96850263`, `J(q*)≈18.89881575`; componentes en el óptimo ≈6.30 y 12.60 (razón 1:2), mientras sus pendientes marginales se compensan.
- **Métodos:** la comprobación numérica usa `minimize_scalar(method='bounded')`, una rutina acotada que en SciPy combina pasos de sección áurea e interpolación parabólica; el Cuaderno 9 implementa sección áurea manual y descenso por gradiente. No confundir las implementaciones.
- **Límites:** el escenario `b=900` se rotula como diagnóstico, no como dato ni rango del caso base. No hay bandas probabilísticas de incertidumbre sin distribución o rango de parámetros.
- **Estado:** guion de trabajo v1.6; pendiente de aprobación editorial. Sin voz ni animación producidas.

## Metadatos de producción

- **Resolución y cuadros por segundo:** 1920×1080, 30 fps.
- **Principio visual:** La bomba de volumen fijo y una única función de costo son el hilo. La revelación central es que el óptimo iguala pendientes, no costos; la restricción se activa en un escenario diagnóstico claramente rotulado.
- **Duración:** se estima a partir del texto hablado (línea **Locución estimada** del guion); sin timestamps ni producción en esta fase.
- **Storyboard:** `storyboard.csv` (esquema común de 16 columnas, una fila por escena). La columna `provisional_start_145ppm` es provisional hasta disponer de marcas de tiempo por palabra de la locución real.
