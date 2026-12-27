# Verificación matemática y modelos — V013

## Modelos y resultados que aparecen en el guion

- **Escena 1 — Una malla que explota al aumentar la dimensión:** N^d celdas con N divisiones por coordenada y dimensión d.
  - Límite o hipótesis: Ejemplo de costo combinatorio de una cuadratura tensorial uniforme; otras cuadraturas pueden explotar estructura y no comparten exactamente ese costo.
- **Escena 2 — Una integral puede convertirse en una esperanza:** I=∫_[0,1]^d f(u)du=E[f(U)], U~Unif([0,1]^d); Î_N=(1/N)Σᵢ f(Uᵢ).
  - Límite o hipótesis: La equivalencia se muestra para el cubo unidad y muestreo uniforme. Para otros dominios/distribuciones aparece una transformación o ponderación.
- **Escena 3 — El promedio tiene variabilidad:** SE(Î_N)≈s/√N; escala típica O(N⁻¹/²).
  - Límite o hipótesis: La aproximación del error estándar requiere varianza finita y condiciones de muestreo apropiadas. No confundir error estándar con error absoluto verdadero.
- **Escena 4 — Un experimento bidimensional que podemos comprobar:** I=(e−1)²≈2.95249244. Semilla 2026, N=100000: MC≈2.94436504; SE≈0.00386189.
  - Límite o hipótesis: Una sola corrida reproducible; el error absoluto observado es ≈0.0081274. No usar el valor exacto como si fuese parte del algoritmo. El error observado equivale a unas 2,1 veces el SE: plausible para una sola corrida.
- **Escena 5 — Al transformar el dominio, vuelve el Jacobiano:** ∫_D f(x)dx=∫_[0,1]^d f(T(u))|det DT(u)|du, para una parametrización adecuada.
  - Límite o hipótesis: La transformación debe cubrir el dominio con las hipótesis necesarias; no basta con deformar puntos sin corregir escala.
- **Escena 6 — Cuasi-Monte Carlo organiza los puntos:** Puntos pseudoaleatorios frente a secuencia de baja discrepancia; igual N, dominio e integrando.
  - Límite o hipótesis: Sobol no debe llamarse simplemente “más uniforme en todo caso”; la ventaja depende de regularidad, dimensión, transformación y función.
- **Escena 7 — Una comparación reproducible en seis dimensiones:** f(u)=exp(−(u₁+…+u₆)); I=(1−e⁻¹)^6≈0.063796887676. Semilla 2026, N=65536: MC≈0.064272643892; SE≈0.000195741530; Sobol scrambled≈0.063797103868. Reproducir con default_rng(2026).random((65536,6)) y qmc.Sobol(d=6, scramble=True, seed=2026).random_base2(16).
  - Límite o hipótesis: No tratar el SE de MC como intervalo formal del resultado Sobol. Una sola corrida Sobol no proporciona por sí sola una estimación convencional de incertidumbre.
- **Escena 8 — Una densidad conjunta también se integra:** p(x,y)=x+y, 0≤x,y≤1; p_X(x)=x+1/2; p_Y(y)=y+1/2; E[X]=E[Y]=7/12.
  - Límite o hipótesis: La densidad integra uno. No confundir este ejemplo probabilístico con la matriz de covarianza del Cuaderno 3.
- **Escena 9 — Elegir entre cuadratura, Monte Carlo y cuasi-Monte Carlo:** Comparar costo, regularidad, dimensión, error y presupuesto de evaluaciones.
  - Límite o hipótesis: No dar una regla universal por dimensión sin considerar integrando y dominio.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Valores añadidos en esta revisión y verificados de forma independiente: en el ejemplo bidimensional, |MC−I|/SE≈2.1; en seis dimensiones, errores absolutos 4.76e−4 (MC) y 2.16e−7 (Sobol), con default_rng(2026).random((65536,6)) y qmc.Sobol(d=6, scramble=True, seed=2026).random_base2(16).

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
