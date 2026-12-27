# Verificación matemática y modelos — V008

## Modelos y resultados que aparecen en el guion

- **Escena 1 — Tres sensores, seis equipos, una pregunta:** X=[[62,2.1,120],[65,2.8,135],[58,1.9,110],[71,4.0,160],[68,3.2,150],[60,2.2,118]].
  - Límite o hipótesis: Datos sintéticos de ejercicio, no mediciones reales de una empresa. Unidades: °C, mm/s y kWh, según el ejemplo del material.
- **Escena 2 — Antes de comparar, centrar:** X_c=X−1μᵀ; μ=(64, 2.7, 132.1667).
  - Límite o hipótesis: Centrado por columna; no estandarizar todavía. La media muestral no es una constante física universal.
- **Escena 3 — La covarianza pregunta si dos variables se acompañan:** S=(X_cᵀX_c)/(n−1). S=[[24.4,3.84,96.6],[3.84,0.64,15.5],[96.6,15.5,388.1667]].
  - Límite o hipótesis: Covarianza muestral con ddof=1. Las unidades de cada entrada son el producto de las unidades de sus dos variables.
- **Escena 4 — Correlación: la misma asociación en una escala común:** R_ij=S_ij/(s_i s_j). r(T,vib)=0.9717; r(T,consumo)=0.9926.
  - Límite o hipótesis: Valores reproducibles con la matriz sintética del Cuaderno 3. No inferir causalidad ni generalizar a población.
- **Escena 5 — Otra matriz: un balance que debe cerrarse:** A=[[4,−1,0],[−1,4,−1],[0,−1,3]], b=(15,10,10)ᵀ, solución x=(5,5,5)ᵀ.
  - Límite o hipótesis: Ejemplo algebraico de sistema lineal del material. No atribuir unidades físicas que no están definidas.
- **Escena 6 — Aproximar una solución y medir el residuo:** x^(k+1)=D⁻¹(b−(L+U)x^k) para Jacobi; r=b−Ax. Para el ejemplo, Jacobi desde 0: iteración 1=(3.75,2.5,3.3333); iteración 5≈(4.9734,4.9468,4.9646), ||r||₂≈0.1684.
  - Límite o hipótesis: No presentar residuo pequeño como garantía universal de error pequeño si A está mal condicionada. La dominancia diagonal estricta del ejemplo da una condición suficiente útil para convergencia de Jacobi.
- **Escena 7 — Una matriz de transición no es un sistema de balance:** P=[[.82,.25,.15],[.10,.60,.20],[.08,.15,.65]], con filas y columnas en el orden normal, alerta, mantenimiento (estados A, B y C del Cuaderno 3); p_(k+1)=P p_k. Sumas de columnas =1.
  - Límite o hipótesis: Convención de vectores columna, como en el Cuaderno 3 y en simulador_markov.html: cada columna suma uno. El Laboratorio 1 usa la convención por filas (p_{k+1}ᵀ=p_kᵀP, filas suman uno) y otra matriz; indicarlo en pantalla. El simulador también tiene tres estados, en otro orden (normal, mantenimiento, alerta) y con otras probabilidades: no identificar sus valores con este ejemplo.
- **Escena 8 — ¿El sistema termina en una distribución estable?:** p*=Pp*, p*≈(0.528846,0.245192,0.225962)ᵀ.
  - Límite o hipótesis: Conclusión de convergencia válida por la positividad de todas las entradas en esta matriz estocástica finita.
- **Escena 9 — Tres trabajos distintos para una misma notación:** Datos: X; balance: Ax=b; Markov: p_(k+1)=Pp_k.
  - Límite o hipótesis: No transferir causalidad desde correlación ni identificar los valores del simulador o del Laboratorio 1 con la matriz P del ejemplo.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
