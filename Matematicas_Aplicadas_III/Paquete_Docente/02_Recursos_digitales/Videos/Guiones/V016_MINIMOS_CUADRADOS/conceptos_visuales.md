# Conceptos visuales — V016 — Cuando una aproximación se convierte en una proyección

Tres espacios que nunca se mezclan: el plano de datos (x, y) con residuos verticales, el espacio de observaciones R³ donde b se proyecta sobre C(A) y el plano de parámetros (intercepto, pendiente) con las curvas de nivel. Cada cambio de espacio se rotula.

## Código visual persistente

- Observaciones (puntos y vector b): naranja `#C15A28`.
- Predicciones, recta ajustada, proyección p y plano C(A): azul `#2463A6`.
- Residuos y vector r: rojo `#C62828`.
- Columnas de A y objetos auxiliares: gris `#8A97A6`.
- Modelos polinomiales: grado 1 azul `#2463A6`, grado 3 verde `#0C8A73`, grado 8 morado `#744FBA`.
- Conjuntos: entrenamiento círculos grises, validación triángulos naranja, prueba cuadrados negros.

## Escena 1 — Tres observaciones que ninguna recta puede satisfacer

- **Ancla de voz:** «Busquemos una recta» (inicio provisional 0:00; voz ≈ 54 s).
- **Objetos:** tres puntos, tres rectas candidatas, recta de prueba, tres segmentos de residuo.
- **Ejes y rangos:** x de −2 a 2, y de −2 a 3, misma escala en ambos ejes.
- **Colores y roles:** puntos naranja (observaciones); rectas candidatas gris; recta y = 1 azul; residuos rojo.
- **Texto en pantalla, en orden:** 1) coordenadas de los puntos; 2) ecuaciones de las tres rectas; 3) «y = 1»; 4) «+1, −2, +1».
- **Datos verificados:** Puntos (1,2), (0,−1), (−1,2). Rectas por pares: y=3x−1; y=−3x−1; y=2. Recta de prueba y=1 con residuos observado − predicho = +1, −2, +1.
- **Estado final:** Tres puntos, la recta y = 1 y sus tres residuos verticales con signo.

## Escena 2 — El mismo ajuste visto como un vector en R³

- **Ancla de voz:** «cambiaremos la forma de mirarlos» (inicio provisional 0:54; voz ≈ 60 s).
- **Objetos:** tres ejes de observación, columnas c₁ y c₂, plano C(A), vector b.
- **Ejes y rangos:** cada eje de −1 a 3.
- **Colores y roles:** b naranja, columnas gris, plano C(A) azul translúcido.
- **Texto en pantalla, en orden:** 1) «misma información; otro espacio»; 2) «Observación 1, 2, 3»; 3) A; 4) c₁ y c₂; 5) «C(A)»; 6) «b = (2, −1, 2)».
- **Datos verificados:** A=[[1,1],[1,0],[1,−1]]; c₁=(1,1,1), c₂=(1,0,−1); C(A)={αc₁+βc₂}; b=(2,−1,2) ∉ C(A).
- **Estado final:** Plano C(A) y vector b fuera de él.

## Escena 3 — La proyección y el residuo perpendicular

- **Ancla de voz:** «La esfera toca el plano por primera vez» (inicio provisional 1:53; voz ≈ 54 s).
- **Objetos:** esfera translúcida, plano C(A), vectores b, p, r, vector normal, miniatura de la vista de datos.
- **Ejes y rangos:** los mismos de la escena 2.
- **Colores y roles:** esfera naranja translúcida; p azul; r rojo; normal gris.
- **Texto en pantalla, en orden:** 1) «x̂ = (1, 0)»; 2) «p = (1, 1, 1)»; 3) «r = (1, −2, 1)»; 4) «‖r‖² = 6»; 5) «Aᵀr = (0, 0)»; 6) «espacio de observaciones» y «vista de datos».
- **Datos verificados:** x̂=(1,0); p=Ax̂=(1,1,1); r=b−p=(1,−2,1); radio de tangencia ‖r‖₂=√6≈2.449; ‖r‖²=6; n ∥ (1,−2,1); Aᵀr=(0,0); en la vista de datos la recta es y=1.
- **Estado final:** Plano, b, p, r perpendicular y panel con x̂, p, r, ‖r‖² y Aᵀr.

## Escena 4 — De la geometría a la suma de cuadrados

- **Ancla de voz:** «Nos da una condición algebraica» (inicio provisional 2:48; voz ≈ 53 s).
- **Objetos:** cadena de tres ecuaciones; cuatro elipses de nivel; punto mínimo.
- **Ejes y rangos:** plano (intercepto θ₀, pendiente θ₁): θ₀ de −1 a 3, θ₁ de −2.5 a 2.5.
- **Colores y roles:** elipses en gradiente de gris; mínimo en azul.
- **Texto en pantalla, en orden:** 1) «Aᵀr = 0»; 2) «Aᵀ(b − Ax̂) = 0»; 3) «AᵀAx̂ = Aᵀb»; 4) «φ(θ) = ½‖Aθ − b‖²»; 5) niveles 3.5, 4, 5, 7; 6) «mínimo en (1, 0)».
- **Datos verificados:** Aᵀr=0 ⇒ AᵀAx̂=Aᵀb con AᵀA=diag(3,2), Aᵀb=(3,0). φ(θ)=½‖Aθ−b‖²=3+½[3(θ₀−1)²+2θ₁²]; mínimo φ=3 en (1,0). Niveles φ=3.5, 4, 5, 7 con semiejes (0.577, 0.707), (0.816, 1), (1.155, 1.414), (1.633, 2).
- **Estado final:** Ecuación normal escrita y elipses de nivel centradas en (1, 0).

## Escena 5 — Por qué QR importa después de encontrar el óptimo

- **Ancla de voz:** «describen el óptimo» (inicio provisional 3:41; voz ≈ 51 s).
- **Objetos:** dos diagramas de ruta, tabla de cuatro filas, pares de barras κ(A) y κ(AᵀA).
- **Ejes y rangos:** barras en escala log₁₀ de 0 a 7.
- **Colores y roles:** ruta normal en rojo, ruta QR en azul; κ(A) azul y κ(AᵀA) rojo.
- **Texto en pantalla, en orden:** 1) «AᵀAx = Aᵀb»; 2) «A = QR → Rx = Qᵀb»; 3) «κ(AᵀA) = κ(A)²»; 4) valores de la tabla.
- **Datos verificados:** κ₂(AᵀA)=κ₂(A)² con rango completo. A=[[1,1],[1,1+ε],[1,1−ε],[1,1+2ε]] (celda comparar_qr del Cuaderno 04): ε=0.5 → 24.1°, κ(A)=4.94, κ(AᵀA)=24.4; ε=0.08 → 4.92°, 23.32, 543.8; ε=0.01 → 0.64°, 179.8, 3.23×10⁴; ε=0.001 → 0.064°, 1790, 3.20×10⁶.
- **Estado final:** Dos rutas y la tabla completa de condición.

## Escena 6 — La familia de curvas también cambia el ajuste

- **Ancla de voz:** «la forma del modelo también es una decisión» (inicio provisional 4:32; voz ≈ 38 s).
- **Objetos:** 48 puntos de entrenamiento, tres curvas polinomiales.
- **Ejes y rangos:** x de −2 a 2; y de −1.5 a 1.6 (los datos van de −1.25 a 1.44).
- **Colores y roles:** entrenamiento en círculos grises; grado 1 azul, grado 3 verde, grado 8 morado.
- **Texto en pantalla, en orden:** 1) «datos sintéticos, semilla 77»; 2) «grado 1, 3, 8»; 3) MSE de entrenamiento de cada grado.
- **Datos verificados:** Datos sintéticos: x=linspace(−2,2,80), y=sin(1.4x)+0.12·ruido, semilla 77; se dibujan solo los 48 puntos de entrenamiento. Grados 1, 3 y 8; MSE de entrenamiento 0.1569, 0.0145 y 0.0124.
- **Estado final:** Tres curvas sobre los puntos de entrenamiento con sus MSE de entrenamiento.

## Escena 7 — La validación revela lo que el ajuste no ve

- **Ancla de voz:** «Se separan en entrenamiento» (inicio provisional 5:10; voz ≈ 54 s).
- **Objetos:** puntos de entrenamiento, validación y prueba; tres curvas; tabla 3×3 de MSE.
- **Ejes y rangos:** los mismos de la escena 6.
- **Colores y roles:** entrenamiento círculos grises, validación triángulos naranja, prueba cuadrados negros; curvas con los colores de la escena 6.
- **Texto en pantalla, en orden:** 1) «entrenamiento 48 · validación 16 · prueba 16»; 2) tabla de MSE; 3) «el grado 3 gana en validación».
- **Datos verificados:** Partición en dos pasos con random_state=12 (test_size=0.4 y luego 0.5): 48/16/16. Modelo make_pipeline(PolynomialFeatures(grado, include_bias=False), StandardScaler(), LinearRegression()). MSE entrenamiento/validación/prueba: grado 1 0.1569/0.1512/0.1749; grado 3 0.0145/0.0117/0.0207; grado 8 0.0124/0.0133/0.0218.
- **Estado final:** Gráfico con los tres conjuntos y tabla de MSE con la fila del grado 3 resaltada en validación.

## Escena 8 — Una proyección explica la mejor aproximación; la validación decide si confiar

- **Ancla de voz:** «En el simulador de proyección» (inicio provisional 6:04; voz ≈ 49 s).
- **Objetos:** miniatura de la proyección 3D, miniatura del conjunto dividido, cuatro tarjetas, captura del simulador.
- **Ejes y rangos:** sin ejes nuevos.
- **Colores y roles:** los de las escenas 3 y 7.
- **Texto en pantalla, en orden:** 1) «datos → espacio de predicciones → proyección → validación»; 2) «simulador de proyección»; 3) «¿Qué evidencia tienes de que el ajuste generaliza?».
- **Datos verificados:** Secuencia «datos → espacio de predicciones → proyección → validación». simulador_proyeccion.html: controles de b (bₓ, bᵧ, b_z), inclinación θ y cizalla s del plano. Pregunta final: «¿Qué evidencia tienes de que el ajuste generaliza?».
- **Estado final:** Secuencia de cuatro tarjetas y la pregunta final.

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
