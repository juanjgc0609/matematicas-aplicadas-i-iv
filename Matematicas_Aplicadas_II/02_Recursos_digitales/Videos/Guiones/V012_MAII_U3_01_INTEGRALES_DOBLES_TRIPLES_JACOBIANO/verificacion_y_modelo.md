# Verificación matemática y modelos — V012

## Modelos y resultados que aparecen en el guion

- **Escena 1 — De una curva a una superficie de pequeños aportes:** ∬_R f(x,y)dA ≈ Σᵢⱼ f(xᵢ*,yⱼ*) ΔAᵢⱼ.
  - Límite o hipótesis: La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.
- **Escena 2 — Refinar la malla y acumular:** R=[−1,1]×[0,1], f=x²+y². ∬_R f dA = ∫₀¹∫₋₁¹(x²+y²)dxdy=4/3.
  - Límite o hipótesis: Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.
- **Escena 3 — Cuando la región no es un rectángulo:** D={(x,y):0≤y≤x≤π/2}; ∬_D 1 dA=∫₀^{π/2}∫₀^x 1 dy dx=π²/8.
  - Límite o hipótesis: Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos. Ejemplo de área propio del video; el Cuaderno 10 integra x³y+cos x sobre el mismo triángulo.
- **Escena 4 — Cambiar el orden sin cambiar la región:** ∫₀^{π/2}∫₀^x 1 dy dx = ∫₀^{π/2}∫_y^{π/2}1 dx dy = π²/8.
  - Límite o hipótesis: Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.
- **Escena 5 — En coordenadas polares, el área pequeña no mide lo mismo:** dA=r dr dθ; |J|=r. Área del disco radio 2: ∫₀^{2π}∫₀² r dr dθ=4π.
  - Límite o hipótesis: Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.
- **Escena 6 — En tres dimensiones, la celda se vuelve volumen:** ∭_V f(x,y,z)dV. Ejemplo de caja unidad: ∭_[0,1]^3 (x+2y+3z)² dV=61/6.
  - Límite o hipótesis: El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.
- **Escena 7 — Cilíndricas y esféricas reorganizan el volumen:** Cilíndricas: dV=r dr dθ dz. Esféricas: dV=ρ² sinφ dρ dφ dθ, con φ desde +z.
  - Límite o hipótesis: Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.
- **Escena 8 — El Jacobiano es la versión local del cambio de escala:** ∫_D f(x)dx=∫_{D*} f(T(u)) |det DT(u)| du, bajo hipótesis de transformación apropiadas.
  - Límite o hipótesis: T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.
- **Escena 9 — Elegir coordenadas también es parte de resolver:** Decisión según geometría: cartesiano, polar, cilíndrico o esférico; orden de integración guiado por la región.
  - Límite o hipótesis: No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Valores añadidos en esta revisión y verificados de forma independiente: sumas de punto medio de x²+y² sobre [−1,1]×[0,1] con mallas 2×2, 4×4 y 8×8: 1.125, 1.28125 y 1.3203125 (exacto 4/3).

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
