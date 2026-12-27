# Verificación matemática y modelos — V011

## Modelos y resultados que aparecen en el guion

- **Escena 1 — Un paso puede mejorar o empeorar la decisión:** f=4(x−1)²+(y+1)². f(2.8,1.7)=20.25. α=.12: x₁=(1.072,1.052), f=4.23144. α=.28: x₁=(−1.232,.188), f=21.33864.
  - Límite o hipótesis: Ejemplo exacto del Cuaderno 7. Ambos pasos parten del mismo punto y utilizan el mismo gradiente inicial. α=.28 supera 2/λ_max(H)=2/8=0.25, el umbral de estabilidad del descenso con paso fijo en este cuadrático; por eso diverge en la dirección x.
- **Escena 2 — El gradiente indica hacia dónde bajar:** p_k=−∇f(x_k); D_uf=∇f·u, ||u||=1.
  - Límite o hipótesis: El gradiente define máximo crecimiento local; no garantiza que cualquier paso finito reduzca la función.
- **Escena 3 — El algoritmo necesita dirección y tamaño de paso:** x_(k+1)=x_k−α_k∇f(x_k).
  - Límite o hipótesis: No sugerir que existe un único α óptimo para cualquier función o punto. El ejemplo numérico de escena 1 muestra una instancia concreta.
- **Escena 4 — Armijo convierte “avanzar bastante” en una condición:** f(x+αp)≤f(x)+cα∇f(x)ᵀp, 0<c<1, p=−∇f(x).
  - Límite o hipótesis: Armijo requiere una dirección de descenso, con ∇fᵀp<0. No fijar c o factor de reducción como universal del curso si la implementación no los especifica.
- **Escena 5 — La curvatura clasifica el terreno:** H_f(x*) simétrico. Definido positivo: mínimo local estricto; definido negativo: máximo local estricto; indefinido: punto silla.
  - Límite o hipótesis: Criterio local para funciones C². No afirmar mínimo global sin convexidad u otro argumento global.
- **Escena 6 — Newton usa la curvatura para escoger el paso:** f(x+s)≈f(x)+∇fᵀs+½sᵀHs; Hs=−∇f.
  - Límite o hipótesis: Este es Newton para minimizar una función escalar; no confundir con Newton para resolver F(x)=0, que usa el Jacobiano del sistema.
- **Escena 7 — BFGS aprende la curvatura mientras avanza:** f(x,y)=100(y−x²)²+(1−x)²; BFGS aproxima la matriz Hessiana inversa a partir de diferencias de gradientes y desplazamientos.
  - Límite o hipótesis: Rosenbrock del Cuaderno 8. No mostrar cifras de iteraciones como ranking sin fijar tolerancias e implementaciones.
- **Escena 8 — ¿De dónde salen los multiplicadores de Lagrange?:** g(x,y)=x+y−1=0. En el óptimo regular: ∇f=λ∇g. Para f=x²+y² (cuadrado de la distancia; mismo minimizador): (2x,2y)=λ(1,1) y x+y=1 ⇒ (x*,y*)=(0.5,0.5), λ=1.
  - Límite o hipótesis: Ejemplo geométrico ilustrativo. La condición exige regularidad ∇g≠0 y es necesaria en todo extremo local regular sobre la restricción, no una garantía automática de mínimo global.
- **Escena 9 — Con desigualdades, importa qué borde está activo:** Minimizar (x−2)²+(y−1)², sujeto a x+y=1, x≥0, y≥0. Solución (1,0). KKT: factibilidad primal/dual, estacionariedad y complementariedad. KKT en (1,0): ∇f=(−2,−2)=−λ(1,1)+μ_x(1,0)+μ_y(0,1) con λ=2, μ_x=0, μ_y=0 (activa degenerada).
  - Límite o hipótesis: Ejemplo de SLSQP en Cuaderno 8. KKT requiere hipótesis de regularidad; en problemas convexos las condiciones adecuadas pueden certificar optimalidad global.
- **Escena 10 — El algoritmo propone; el modelo y las condiciones justifican:** Descenso: x_{k+1}=x_k−α_k∇f. Lagrange: ∇f=λ∇g. KKT para desigualdades.
  - Límite o hipótesis: No presentar algoritmo como certificación de un óptimo global. Separar salida computacional de argumento matemático.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Valores añadidos en esta revisión y verificados de forma independiente: 2/λ_max(H)=2/8=0.25 para f=4(x−1)²+(y+1)²; en el ejemplo KKT, la proyección de (2,1) sobre la recta x+y=1 es (1,0), ∇f(1,0)=(−2,−2), λ=2, μ_x=0, μ_y=0; con la distancia sin elevar al cuadrado, el multiplicador de Lagrange en (0.5,0.5) sería 1/√2.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
