# Conceptos visuales — V014 — Cuando una solución no merece confianza

Tres canales persistentes abren y cierran el episodio; en medio, dos ejemplos numéricos rotulados como cortes de experimento (Cuaderno 01 y Hilbert 12) y el sistema 2×2 del simulador. La comparación residuo, error y condición se hace siempre en escala logarítmica.

## Código visual persistente

- Incógnita x, señales y soluciones: azul `#2463A6`.
- Observaciones b: naranja `#C15A28`.
- Matriz u operador A y factores P, L, U: gris pizarra `#596C80`.
- Residuo: rojo `#C62828`.
- Error hacia delante: morado `#744FBA`.
- Número de condición κ₂: verde `#0C8A73`.
- Rótulos de cambio de ejemplo: tarjeta blanca con borde gris, siempre en la franja superior.

## Escena 1 — La respuesta parece perfecta

- **Ancla de voz:** «Tres sensores reciben mezclas de tres señales» (inicio provisional 0:00; voz ≈ 42 s).
- **Objetos:** tres curvas de señal ocultas, tres canales de mezcla, tres lecturas, un vector solución y una barra de residuo.
- **Ejes y rangos:** sin ejes numéricos; la barra de residuo es cualitativa (de longitud completa a casi cero).
- **Colores y roles:** señales y solución en azul (incógnita); lecturas en naranja (observaciones); canales en gris (operador); residuo en rojo.
- **Texto en pantalla, en orden:** 1) «Lecturas» al aparecer las salidas; 2) «Solución calculada»; 3) «residuo ≈ 0»; 4) pregunta «¿Recuperamos bien las señales?»; rótulo permanente de ilustración esquemática.
- **Datos verificados:** Esquema A x = b sin valores numéricos: tres señales x₁, x₂, x₃; tres lecturas b₁, b₂, b₃; barra «residuo ≈ 0». Rótulo fijo: «Ilustración esquemática sin escala: no son sensores ni unidades reales».
- **Estado final:** Tres canales congelados con la solución y el residuo casi nulo; pregunta visible.

## Escena 2 — Del sistema directo al problema inverso

- **Ancla de voz:** «la relación es A por equis igual a be» (inicio provisional 0:42; voz ≈ 45 s).
- **Objetos:** vectores x y b como columnas, matriz A como bloque, tres tarjetas de pregunta.
- **Ejes y rangos:** sin ejes; diagrama de flujo horizontal.
- **Colores y roles:** x azul, b naranja, A gris; tarjetas de pregunta en blanco con borde gris.
- **Texto en pantalla, en orden:** 1) «x → A → b»; 2) «Ax = b»; 3) flechas invertidas; 4) «¿existe?»; 5) «¿es única?»; 6) «¿es estable frente a los datos?».
- **Datos verificados:** x → A → b; Ax = b; rótulos «¿existe?», «¿es única?», «¿es estable frente a los datos?».
- **Estado final:** Matriz A al centro con las tres preguntas visibles a la derecha.

## Escena 3 — Un pivote que obliga a cambiar de fila

- **Ancla de voz:** «su primera entrada es cero» (inicio provisional 1:26; voz ≈ 54 s).
- **Objetos:** matriz A 3×3, vectores x y b, matrices P, L, U, vector intermedio y.
- **Ejes y rangos:** sin ejes; matrices con entradas exactas.
- **Colores y roles:** x e y en azul, b y Pᵀb en naranja, A en gris; a₁₁ = 0 resaltada en rojo hasta el intercambio; P en gris claro, L y U en gris con su triángulo no nulo sombreado.
- **Texto en pantalla, en orden:** 1) «Ejemplo numérico del Cuaderno 01; no es la matriz del esquema de sensores»; 2) A, x, b; 3) «pivote cero»; 4) A = P·L·U; 5) Ly = Pᵀb; 6) Ux = y; 7) «x = (1, 2, −1)».
- **Datos verificados:** A=[[0,2,1],[1,1,0],[2,0,1]], x=[1,2,−1], b=Ax=[3,3,1]. P=[[0,1,0],[0,0,1],[1,0,0]], L=[[1,0,0],[0,1,0],[0.5,0.5,1]], U=[[2,0,1],[0,2,1],[0,0,−1]], con A=P·L·U (convención de scipy.linalg.lu). Pᵀb=[1,3,3]; Ly=Pᵀb da y=[1,3,1]; Ux=y da x=[1,2,−1].
- **Estado final:** Factorización completa visible y solución comprobada.

## Escena 4 — ¿Hay solución, una sola o muchas?

- **Ancla de voz:** «Lo decisivo es la relación entre las columnas» (inicio provisional 2:21; voz ≈ 46 s).
- **Objetos:** cubo de referencia de R³ con tres columnas; plano R² con la recta C(A₁); vectores b_dentro y b_fuera; segmento de distancia mínima.
- **Ejes y rangos:** izquierda: ejes x₁, x₂, x₃ de −3 a 3; derecha: ejes y₁ de −2 a 3 e y₂ de −1 a 7.
- **Colores y roles:** columnas de A en gris; b_dentro y b_fuera en naranja; recta C(A₁) en azul claro; segmento de distancia en rojo.
- **Texto en pantalla, en orden:** 1) «rango 3»; 2) «rango 1»; 3) «b dentro de C(A₁)»; 4) «b fuera de C(A₁)»; 5) «el rango cuenta direcciones independientes».
- **Datos verificados:** Panel izquierdo: A del Cuaderno 01, rango 3, C(A)=R³. Panel derecho: A₁=[[1,−2,−2],[3,−6,−6]], rango 1, C(A₁)=recta generada por (1,3), dim N(A₁)=2; b_dentro=(2,6)=A₁·(2,0,0) es compatible; b_fuera=(1,0) es incompatible (menor residuo posible ‖A₁x−b‖₂≈0.9487).
- **Estado final:** Dos paneles con rango 3 y rango 1; b_fuera señalado como incompatible.

## Escena 5 — Hilbert: otro sistema, otra pregunta

- **Ancla de voz:** «construimos deliberadamente una matriz de Hilbert» (inicio provisional 3:07; voz ≈ 54 s).
- **Objetos:** mapa de calor 12×12 de H₁₂, vector x_true, vector x̂, tres barras indicadoras.
- **Ejes y rangos:** barras en escala log₁₀ de −17 a 17, con marcas cada 4 décadas; mapa de calor con escala de color logarítmica de 1/23 a 1.
- **Colores y roles:** residuo en rojo, error hacia delante en morado, κ₂ en verde; mapa de calor en grises.
- **Texto en pantalla, en orden:** 1) «Caso numérico deliberadamente mal condicionado: Hilbert 12»; 2) «x_true = (1, …, 1)»; 3) «residuo relativo ≈ 1.15×10⁻¹⁶»; 4) «error relativo ≈ 0.129»; 5) «κ₂ ≈ 1.71×10¹⁶»; 6) «resultados en doble precisión».
- **Datos verificados:** H₁₂[i,j]=1/(i+j−1), i,j=1…12; x_true=(1,…,1); b=H₁₂·x_true. En doble precisión: residuo relativo ‖H₁₂x̂−b‖₂/‖b‖₂≈1.15×10⁻¹⁶; error relativo hacia delante ‖x̂−x_true‖₂/‖x_true‖₂≈0.129 (≈13 %); κ₂(H₁₂)≈1.71×10¹⁶ (valor exacto, calculado con 50 dígitos; np.linalg.cond en doble precisión devuelve ≈1.6×10¹⁶ y depende de la biblioteca).
- **Estado final:** Tres indicadores en escala log₁₀: residuo ≈10⁻¹⁶, error ≈10⁻¹, condición ≈10¹⁶.

## Escena 6 — Qué significa estar mal condicionado

- **Ancla de voz:** «acercar dos columnas de una matriz» (inicio provisional 4:00; voz ≈ 47 s).
- **Objetos:** dos columnas como flechas, punto solución sin perturbar, punto solución perturbado, barra κ₂.
- **Ejes y rangos:** plano de columnas de −0.5 a 2.5 en ambos ejes; plano de soluciones x₁ de −0.5 a 2.5, x₂ de −0.5 a 2.5; κ₂ en escala log₁₀ de 0 a 3.
- **Colores y roles:** columnas en gris, solución sin perturbar en azul, solución perturbada en azul con contorno morado, δ en naranja, κ₂ en verde.
- **Texto en pantalla, en orden:** 1) «A = [[1,1],[1,1+ε]], b = [2, 2+δ]»; 2) «ε = 0.1 → κ₂ ≈ 42»; 3) «ε = 0.01 → κ₂ ≈ 402»; 4) «δ = 0.02»; 5) «κ mide sensibilidad, no el error de esta corrida».
- **Datos verificados:** A=[[1,1],[1,1+ε]], b=[2,2+δ] (simulador de condicionamiento). Sin perturbación x=(2,0). ε=0.1, δ=0.02: x=(1.8,0.2), κ₂(A)≈42.08. ε=0.01, δ=0.02: x=(0,2), κ₂(A)≈402.0. Cota: ‖Δx‖/‖x‖ ≤ κ₂(A)·‖Δb‖/‖b‖.
- **Estado final:** Columnas casi paralelas, solución perturbada (0, 2) junto a la original (2, 0) y κ₂ ≈ 402.

## Escena 7 — Tres diagnósticos, tres preguntas

- **Ancla de voz:** «conviene separar tres diagnósticos» (inicio provisional 4:47; voz ≈ 41 s).
- **Objetos:** tres paneles con pregunta, valor y un icono mínimo (direcciones, barra de residuo, barra de condición).
- **Ejes y rangos:** sin ejes nuevos; las barras conservan la escala log₁₀ de la escena 5.
- **Colores y roles:** panel de rango en azul, panel de residuo en rojo, panel de condición en verde.
- **Texto en pantalla, en orden:** 1) «Rango: ¿hay información suficiente?» con «exacto 12 · numérico 11»; 2) «Residuo: ¿reproduce los datos?» con «1.15×10⁻¹⁶»; 3) «Condición: ¿es estable?» con «1.71×10¹⁶».
- **Datos verificados:** Hilbert 12: rango exacto 12 (H₁₂ es definida positiva); np.linalg.matrix_rank con la tolerancia por defecto devuelve 11; residuo relativo ≈1.15×10⁻¹⁶; κ₂≈1.71×10¹⁶.
- **Estado final:** Tres paneles: «¿hay información suficiente?», «¿reproduce los datos?», «¿es estable?», con sus valores de H₁₂.

## Escena 8 — De la solución a la confianza

- **Ancla de voz:** «En el simulador de condicionamiento» (inicio provisional 5:29; voz ≈ 33 s).
- **Objetos:** tres canales del inicio, vector solución, tres insignias de diagnóstico, controles del simulador.
- **Ejes y rangos:** sin ejes.
- **Colores y roles:** mismos colores de rol de la escena 1; insignias con los colores de la escena 7.
- **Texto en pantalla, en orden:** 1) «rango · residuo · condición»; 2) «Separación ε» y «Perturbación δ en b₂»; 3) «¿Cuánta información había y qué tan sensible es la respuesta?».
- **Datos verificados:** Tarjeta «rango · residuo · condición»; controles del simulador «Separación ε» y «Perturbación δ en b₂»; pregunta final «¿Cuánta información había y qué tan sensible es la respuesta?».
- **Estado final:** Canales de la apertura con los tres diagnósticos y la pregunta final.

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
