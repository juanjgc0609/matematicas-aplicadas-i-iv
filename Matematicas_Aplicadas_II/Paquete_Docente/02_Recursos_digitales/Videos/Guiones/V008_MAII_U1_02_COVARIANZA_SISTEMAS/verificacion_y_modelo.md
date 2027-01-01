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
- **Escena 7 — Cuando la matriz viene de un fenómeno: la aleta:** θ''=m²θ con m=10 m⁻¹, L=10 cm, θ(0)=80 K, θ'(L)=0; ecuación de cada nodo −θ_{i−1}+(2+m²h²)θ_i−θ_{i+1}=0; punta exacta θ(L)=80/cosh(1)≈51,84 K.
  - Límite o hipótesis: Aleta de aluminio del Cuaderno 3, §6: k=200 W/(m·K), h=25 W/(m²·K), diámetro 5 mm, punta aislada. La diferencia centrada tiene error de orden h²; no presentar la matriz como exacta respecto de la ecuación diferencial.
- **Escena 8 — Aprovechar la estructura o pagar por ignorarla:** ρ_J=2cos(π/(2n))/(2+(mh)²); con n=40, ρ_J≈0,99892 y ρ_GS=ρ_J²≈0,99783; iteraciones para reducir el error 10⁶ veces: 12 749 (Jacobi) y 6 375 (Gauss–Seidel). Thomas ≈8n operaciones; matriz completa ≈(2/3)n³; con n=3000, 72 MB frente a 72 kB. Error en la punta con n=40: 1,0×10⁻³ K.
  - Límite o hipótesis: Número de iteraciones estimado con log(10⁻⁶)/log ρ, no contado en una corrida concreta. ρ_GS=ρ_J² vale para esta matriz tridiagonal. Los tiempos de cómputo dependen del equipo: no mostrar milisegundos como cifras absolutas.
- **Escena 9 — Tres orígenes para una misma notación:** Datos: X; balance: Ax=b; aleta: Aθ=d tridiagonal. Iteraciones de Jacobi con 20 y 40 tramos: 3 186 y 12 749 (se multiplican por unas cuatro).
  - Límite o hipótesis: No transferir causalidad desde correlación. El simulador de sistemas lineales usa la misma aleta; la placa del Laboratorio 1 es bidimensional, su matriz tiene cinco diagonales no nulas y no se identifica con la de la aleta.

## Estado de verificación

Las cifras de las escenas 7 a 9 se reproducen con el código del Cuaderno 3, §6 y Ejemplo resuelto 2. Las de las escenas 1 a 6 se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
