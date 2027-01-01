# Verificación matemática y modelos — V010

## Modelos y resultados que aparecen en el guion

- **Escena 1 — Una pequeña variación puede cambiar la salida:** Δz≈? con Δx y Δy pequeños.
  - Límite o hipótesis: Ejemplo geométrico conceptual; no presentar todavía una aproximación lineal como exacta.
- **Escena 2 — Las derivadas parciales son cortes de la misma superficie:** f=x²+2y²; f(1,1)=3; f_x=2x→2; f_y=4y→4 en (1,1).
  - Límite o hipótesis: Las otras variables se mantienen constantes al calcular cada parcial. Las pendientes son locales y dependen del punto.
- **Escena 3 — El plano tangente reúne los dos cambios:** z≈3+2(x−1)+4(y−1)=2x+4y−3.
  - Límite o hipótesis: La aproximación lineal es local y requiere diferenciabilidad; no es una identidad global.
- **Escena 4 — El gradiente responde dónde crece más rápido:** ∇f=(f_x,f_y); D_uf=∇f·u. En (1,1), ∇f=(2,4); para u=(3/5,4/5), D_uf=4.4; ||∇f||=2√5.
  - Límite o hipótesis: u debe ser unitario para interpretar D_uf como tasa por unidad de distancia. El gradiente señala máximo crecimiento, no descenso.
- **Escena 5 — Tener parciales no basta para tener un buen plano:** f(a+h)=f(a)+∇f(a)·h+o(||h||). Contraejemplo: f=xy/√(x²+y²), f(0,0)=0; f_x(0,0)=f_y(0,0)=0, pero |f(t,t)−0|/‖(t,t)‖=1/2 ↛ 0.
  - Límite o hipótesis: La continuidad de parciales en una vecindad es suficiente, no necesaria, para diferenciabilidad. No afirmar que parciales existentes bastan.
- **Escena 6 — Cuando la salida tiene varias componentes, aparece el Jacobiano:** F(x₁,x₂)=(x₁²+e^{x₂}, x₁x₂+sin x₁); J_F=[[2x₁,e^{x₂}],[x₂+cos x₁,x₁]].
  - Límite o hipótesis: El Jacobiano tiene filas asociadas a componentes de salida y columnas a variables de entrada. No confundir con el determinante Jacobiano de cambio de variables de V012.
- **Escena 7 — Las derivadas también se encadenan:** g(x)=(x²,e^x), h(u,v)=u+2v; d(h∘g)/dx=[1,2]·[2x,e^x]ᵀ=2x+2e^x.
  - Límite o hipótesis: El ejemplo es escalar de salida y una entrada; la regla matricial generaliza esta composición.
- **Escena 8 — La curvatura aparece en el Hessiano:** H_f=[[f_xx,f_xy],[f_yx,f_yy]]. Para f=x²+2y²: H=diag(2,4).
  - Límite o hipótesis: Si f es de clase C² cerca del punto, el teorema de Schwarz garantiza f_xy=f_yx y el Hessiano es simétrico. No concluir mínimo solo por “curvatura positiva” en un corte.
- **Escena 9 — El Jacobiano también guía la búsqueda de una raíz:** F(u,v)=(u²+v²−1, u−v−0.2); J=[[2u,2v],[1,−1]]; J_F(x_k)s_k=−F(x_k); x_(k+1)=x_k+s_k.
  - Límite o hipótesis: Cuaderno 8. Para x0=(0.8,0.4), el método converge a la raíz (0.8,0.6) con el sistema del ejemplo. No confundir este algoritmo con Newton de optimización, que usa gradiente y Hessiano.
- **Escena 10 — Los errores de medición también se transforman:** |Δy|≲|J|δ. Ejemplo del Cuaderno 6, §6: g(x)=(x₁+2x₂, x₁x₂), x=(2, 3), δ=(0,2; 0,3), J=[[1,2],[3,2]]; cota lineal (0,8; 1,2); vértices exactos de la segunda salida +1,26 y −1,14; la diferencia 0,06 es δ₁δ₂.
  - Límite o hipótesis: Propagación de primer orden de errores acotados, sin supuestos probabilísticos; la cota por componentes es más pesimista que el paralelogramo.
- **Escena 11 — De la pendiente local a una decisión:** Primer orden: ∇f. Segundo orden: H_f. Aproximación: f(x+h)≈f(x)+∇fᵀh+½hᵀH_fh.
  - Límite o hipótesis: No introducir aún un algoritmo de minimización ni afirmar que el gradiente siempre lleva a un óptimo global.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Valor añadido en esta revisión y verificado de forma independiente: para f=xy/√(x²+y²) con f(0,0)=0, f_x(0,0)=f_y(0,0)=0 y |f(t,t)|/‖(t,t)‖=1/2 para todo t≠0.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
