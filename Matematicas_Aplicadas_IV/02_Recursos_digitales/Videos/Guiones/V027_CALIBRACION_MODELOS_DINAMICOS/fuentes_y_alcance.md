# Fuentes y alcance — V027

## Materiales primarios

- `03_Experimentos_de_aprendizaje/Notebooks/Unidad_3/Cuaderno_12_calibracion_y_validacion_de_modelos_dinamicos.ipynb` (modelo de dos compartimentos, 51 tiempos en [0,10], error de medición de amplitud 0,008, validación con índice múltiplo de 5; integración desde t=0; secciones 2 a 4).
- `04_Evaluacion_de_resultados/Evaluaciones/Entrega_07_calibracion_dinamica.ipynb` (versión de estudiante: calibración de y′=−ky con observación z=cAe^(−kt) e identificabilidad del producto cA).
- `Paquete_Docente/Evaluaciones/Entrega_07_calibracion_dinamica.ipynb` (versión docente; incluye el modelo de dos compartimentos con la misma corrección de la condición inicial).
- `03_Experimentos_de_aprendizaje/Laboratorios/Laboratorio_03_equilibrios_no_lineales_calibracion.ipynb` (calibración de un modelo SIR con datos de casos e identificabilidad; el video no reproduce su caso).
- `02_Recursos_digitales/Simuladores_y_herramientas/simulador_calibracion_dinamica.html` (calibración de un modelo logístico con parámetros r y K y validación por extrapolación en t=8 y t=9; otro modelo).
- Resultado de aprendizaje: RA6.
- Catálogo oficial del curso: `02_Recursos_digitales/Videos/README.md`, ID `VID-MAIV-U3-03`.

## Límites y fidelidad

Construir la calibración dinámica como problema inverso y explicar residuos, mínimos cuadrados no lineales, Jacobiano de sensibilidad, identificabilidad, partición de entrenamiento y validación y diagnóstico de residuos, sin presentar el optimizador como garantía de verdad.

Las cifras de ajuste proceden de las secciones 2 y 3 del Cuaderno 12 re-ejecutadas con SciPy 1.18.1 tras imponer la condición inicial en t=0; dependen de la semilla, del ruido y de la versión de SciPy y no se generalizan a otras realizaciones. El simulador usa otro modelo y otra forma de validación.
