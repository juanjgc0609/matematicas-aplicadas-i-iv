# Verificación matemática y modelos — V013

## Modelos y resultados que aparecen en el guion

- **Escena 1 — ¿Cuánta membrana lleva una cubierta curva?:** z=xy/c con c=20 m sobre [−10,10]² m; planta 400 m².
  - Límite o hipótesis: Cubierta del Cuaderno 12, §4. La respuesta numérica se da en la escena 5.
- **Escena 2 — Dos parámetros para describir una superficie:** r(ρ,θ)=(ρcosθ, ρsenθ, ρ²/(4f)), f=1,2 m, a=1,5 m; N=r_ρ×r_θ; para una gráfica, N=(−f_x,−f_y,1).
  - Límite o hipótesis: En el vértice ρ=0 el vector r_θ se anula: es un defecto de las coordenadas polares, no de la superficie.
- **Escena 3 — El área es una suma de paralelogramos:** A=∬_D‖r_u×r_v‖du dv; esfera: dS=R²senφ dφ dθ, A=4πR²; antena: A=(8πf²/3)[(1+a²/(4f²))^{3/2}−1]≈7,7195 m²; apertura πa²≈7,0686 m² (+9,2 %).
  - Límite o hipótesis: Fórmula cerrada de la antena y valor numérico del Cuaderno 12, §2; el área no depende de la parametrización elegida.
- **Escena 4 — Integrar sobre una superficie: el casco de un tanque:** M=∬_S δ dS; R=2 m, acero 7850 kg/m³, espesor de 4 a 8 mm; M≈1291,6 kg frente a 1183,8 kg; z̄≈0,917 m frente a R/2=1 m.
  - Límite o hipótesis: Casco del Cuaderno 12, §3. No es un tanque real; el espesor lineal en φ es un supuesto del ejemplo.
- **Escena 5 — Cuando no hay primitiva: reglas de producto:** A=∬√(1+(x²+y²)/c²)dA≈431,6148 m²; Gauss 4×4 (16 evaluaciones): error ≈3,9×10⁻⁴; Gauss 8×8: ≈1,1×10⁻⁹; trapecio 33×33 (1089): error ≈5,6×10⁻².
  - Límite o hipótesis: Errores respecto de una referencia calculada con dblquad y tolerancia 10⁻¹³, como en el Cuaderno 12, §4.
- **Escena 6 — El precio de la dimensión:** n^d evaluaciones; con n=4: 16, 64, 4096 y 1 048 576 para d=2, 3, 6 y 10; con n=10 y d=10: 10¹⁰.
  - Límite o hipótesis: No desarrollar métodos alternativos; basta con decir que hay otras técnicas fuera del alcance del curso.
- **Escena 7 — Mirar el integrando antes de aumentar puntos:** ∬_{[0,1]²}(x²+y²)^{−1/2}dA=2ln(1+√2)≈1,762747; Gauss 64×64: error ≈1,0×10⁻⁴; en polares: 2∫_0^{π/4}secθ dθ, error del orden de 10⁻¹⁶.
  - Límite o hipótesis: Ejemplo del Cuaderno 12, §4.2; la integral impropia converge, y solo se calcula numéricamente.
- **Escena 8 — La cúpula bajo el sol:** P=I_0∬_S max(0,n·s)dS; R=10 m, I_0=900 W/m²; πR²I_0≈282,7 kW; P/(πR²I_0)=(1+sen e)/2: 1; 0,75; 0,587 para e=90°, 30°, 10°.
  - Límite o hipótesis: Radiación directa únicamente, sin difusa ni sombras; la fórmula (1+sen e)/2 es la del Cuaderno 12, §5 y se verifica numéricamente allí.

## Estado de verificación

Todas las cifras se reproducen con el código del Cuaderno 12 de Matemáticas Aplicadas II (§§2 a 5), que usa `dblquad` como referencia y reglas de Gauss–Legendre y del trapecio de producto. Se recalcularon de forma independiente para este guion.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
