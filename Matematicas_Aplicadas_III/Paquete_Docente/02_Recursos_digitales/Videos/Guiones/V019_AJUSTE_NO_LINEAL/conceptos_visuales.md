# Conceptos visuales — V019 — Una curva puede ajustarse y aun así no contar toda la historia

Dos experimentos que nunca comparten pantalla: el Experimento A (5 observaciones, naranja) para ajuste e identificabilidad y el Experimento B (35 observaciones, morado) para los pasos GN y LM. Cada cambio de experimento lleva un rótulo persistente.

## Código visual persistente

- Experimento A (puntos y rótulo): naranja `#C15A28`.
- Experimento B (puntos y rótulo): morado `#744FBA`.
- Curva ajustada o actual: azul `#2463A6`.
- Residuos y paso GN completo: rojo `#C62828`.
- Pasos LM y dirección singular débil: verde `#0C8A73` (μ = 1 y v₃); naranja `#C15A28` para μ = 0.1 solo dentro del Experimento B, donde no hay puntos naranjas.
- Objetos auxiliares y curvas de nivel: gris `#8A97A6`.

## Escena 1 — Cinco observaciones, tres parámetros

- **Ancla de voz:** «cinco observaciones de una respuesta que decae» (inicio provisional 0:00; voz ≈ 43 s).
- **Objetos:** cinco puntos, rótulo del experimento, tres etiquetas de parámetro.
- **Ejes y rangos:** t de −0.2 a 4.5; y de 0 a 5.5.
- **Colores y roles:** puntos del Experimento A en naranja; rótulo en tarjeta blanca con borde naranja.
- **Texto en pantalla, en orden:** 1) «Experimento A · 5 observaciones»; 2) «amplitud · tasa · fondo»; 3) «¿Buen ajuste = parámetros identificados?».
- **Datos verificados:** Experimento A: t=[0,1,2,3,4], y=[5.0,3.1,2.0,1.3,0.9]; modelo h(t)=a·e^(−kt)+c con amplitud a, tasa k y fondo c.
- **Estado final:** Cinco puntos con rótulo persistente y la pregunta «¿ajustar es identificar?».

## Escena 2 — El modelo y sus parámetros

- **Ancla de voz:** «un modelo de decaimiento con nivel de fondo» (inicio provisional 0:43; voz ≈ 52 s).
- **Objetos:** curva del modelo, cinco segmentos de residuo, tres deslizadores, fórmula de φ.
- **Ejes y rangos:** los de la escena 1.
- **Colores y roles:** curva azul; residuos rojo; deslizadores a, k, c en gris.
- **Texto en pantalla, en orden:** 1) «a · e^(−kt) + c»; 2) «a: amplitud · k: tasa · c: fondo»; 3) «rᵢ = h(tᵢ) − yᵢ»; 4) «φ(θ) = ½‖r(θ)‖²».
- **Datos verificados:** h(t;a,k,c)=a·e^(−kt)+c; r_i(θ)=h(t_i;θ)−y_i; φ(θ)=½‖r(θ)‖². Deslizadores centrados en θ*≈(4.70, 0.512, 0.294): a de 3.5 a 6, k de 0.3 a 0.8, c de 0 a 0.6 (rangos ilustrativos).
- **Estado final:** Curva en θ* con sus cinco residuos y la fórmula de φ.

## Escena 3 — El modelo se puede aproximar localmente por uno lineal

- **Ancla de voz:** «El Jacobiano reúne las sensibilidades» (inicio provisional 1:35; voz ≈ 45 s).
- **Objetos:** curvas de nivel de φ, curvas de nivel de m, punto actual, curva t-y.
- **Ejes y rangos:** plano (k, c): k de 0.2 a 0.9, c de −0.2 a 0.8; plano t-y como en la escena 1.
- **Colores y roles:** curvas de φ en gris; curvas de m en azul discontinuo; punto actual naranja.
- **Texto en pantalla, en orden:** 1) «a fijo»; 2) «φ real»; 3) «modelo local de Gauss–Newton»; 4) «r(θ + p) ≈ r(θ) + Jp»; 5) «JᵀJp = −Jᵀr».
- **Datos verificados:** r(θ+p)≈r(θ)+Jp, con J_ij=∂r_i/∂θ_j; modelo local m(p)=½‖r(θₖ)+Jₖp‖²; paso de Gauss–Newton: JᵀJp=−Jᵀr.
- **Estado final:** Curvas de nivel reales y locales superpuestas, coincidentes cerca del punto actual.

## Escena 4 — Experimento B: cuando el paso de Gauss–Newton se excede

- **Ancla de voz:** «Ahora cambiamos de experimento» (inicio provisional 2:20; voz ≈ 44 s).
- **Objetos:** 35 puntos, curva inicial, curva tras el paso GN, indicador de costo.
- **Ejes y rangos:** t de −0.2 a 4.2; y de −0.5 a 3.2.
- **Colores y roles:** puntos del Experimento B en morado; curva inicial gris; paso GN rojo.
- **Texto en pantalla, en orden:** 1) «Experimento B · 35 observaciones sintéticas · semilla 13»; 2) «p₀ = (1.2, 0.25, 0.1)»; 3) «costo 4.588 → 52.92»; 4) «amplitud negativa».
- **Datos verificados:** Experimento B: semilla 13, t=linspace(0,4,35), y=2.4e^(−0.75t)+0.35+0.04·N(0,1), p₀=(1.2, 0.25, 0.1). Costo inicial 4.58812; paso GN completo → (−0.0685, 1.5041, 2.7555), costo 52.9201.
- **Estado final:** Curva tras el paso GN, rotulada «amplitud negativa», y costo 52.92.

## Escena 5 — El mismo Experimento B, ahora con amortiguamiento

- **Ancla de voz:** «Levenberg–Marquardt amortigua el desplazamiento» (inicio provisional 3:04; voz ≈ 43 s).
- **Objetos:** 35 puntos, curva inicial, dos curvas amortiguadas, tabla de cuatro valores de μ.
- **Ejes y rangos:** los de la escena 4.
- **Colores y roles:** puntos morado; μ = 0.1 naranja; μ = 1 verde; tabla en gris.
- **Texto en pantalla, en orden:** 1) «mismos 35 puntos y mismo p₀»; 2) «(JᵀJ + μI)p = −Jᵀr»; 3) tabla μ = 0.1, 1, 3, 10 con costos.
- **Datos verificados:** (JᵀJ+μI)p=−Jᵀr. Desde p₀: μ=0.1 → (1.5060, 0.9369, 1.0422), costo 2.74403; μ=1 → (1.7941, 0.7395, 0.5999), costo 0.54453; μ=3 → costo 0.725; μ=10 → costo 1.568. Ajuste final LM: (2.403887, 0.738314, 0.349615), costo 0.0335814.
- **Estado final:** Dos curvas amortiguadas sobre los 35 puntos y la tabla de costos por μ.

## Escena 6 — Volvemos al Experimento A: ajustar no es identificar

- **Ancla de voz:** «Regresemos ahora al Experimento A» (inicio provisional 3:47; voz ≈ 61 s).
- **Objetos:** cinco puntos, curva ajustada, curva θ*+0.1·v₃, curva θ*+0.1·v₁, tres barras de σ.
- **Ejes y rangos:** t-y como en la escena 1; σ en escala lineal de 0 a 7.
- **Colores y roles:** puntos naranja; ajuste azul; curva por v₃ verde discontinua; curva por v₁ morado discontinua; barras gris con σ₃ en rojo.
- **Texto en pantalla, en orden:** 1) «Experimento A · 5 observaciones»; 2) «θ* = (4.70, 0.512, 0.294)»; 3) «σ(J) = 6.25 · 1.37 · 0.299»; 4) «dirección débil v₃: separación 0.024»; 5) «dirección fuerte v₁: separación 0.327».
- **Datos verificados:** θ*=(4.702738, 0.512038, 0.294305); ‖r‖≈0.0221368; σ(J)≈(6.247545, 1.373571, 0.299021); κ(J)≈20.89. v₃≈(−0.685, 0.164, 0.710); θ*+0.1·v₃=(4.6342, 0.5284, 0.3653): separación máxima 0.024 en t∈[0,4]; con 0.1·v₁ la separación es 0.327. Correlación estimada k–c: 0.944.
- **Estado final:** Ajuste del Experimento A, barras singulares y las dos curvas de comparación.

## Escena 7 — Los residuos todavía tienen algo que decir

- **Ancla de voz:** «Un número pequeño de error» (inicio provisional 4:48; voz ≈ 57 s).
- **Objetos:** curva y puntos, gráfico de residuos, barras singulares, captura del simulador, tarjeta de métodos.
- **Ejes y rangos:** residuos: t de 0 a 4, r de −0.02 a 0.02 con línea en cero.
- **Colores y roles:** residuos rojo; atípico del simulador con contorno negro; tarjeta gris.
- **Texto en pantalla, en orden:** 1) «residuos frente al tiempo»; 2) «escenario del simulador: dato atípico»; 3) «L2 frente a Huber»; 4) «lm: sin cotas, pérdida lineal»; 5) «trf: cotas y pérdidas robustas».
- **Datos verificados:** Residuos del Experimento A en θ* (modelo − dato): (−0.0030, 0.0125, −0.0168, 0.0064, 0.0008). simulador_gauss_newton.html: «Magnitud del dato atípico», «Función de pérdida» (L2 o Huber), «Duración observada T». SciPy: method=lm sin cotas y solo loss=linear; method=trf admite cotas y Huber.
- **Estado final:** Tres paneles y la tarjeta «lm: sin cotas, pérdida lineal · trf: cotas y Huber».

## Escena 8 — La respuesta debe incluir sus límites

- **Ancla de voz:** «Si los datos solo cubren una ventana corta» (inicio provisional 5:45; voz ≈ 36 s).
- **Objetos:** cinco puntos, curva ajustada extendida, curva alternativa, zona sombreada, ficha.
- **Ejes y rangos:** t de 0 a 12; y de 0 a 5.5.
- **Colores y roles:** zona observada en gris claro; ajuste azul; alternativa verde discontinua; extrapolación desaturada.
- **Texto en pantalla, en orden:** 1) «zona observada: t ∈ [0, 4]»; 2) «t = 12: 0.304 frente a 0.443»; 3) ficha de siete elementos.
- **Datos verificados:** Extrapolación: en t=8, ajuste 0.373 y alternativa θ*+0.2·v₃ 0.495; en t=12, 0.304 y 0.443. Ficha: modelo, datos, inicialización, restricciones, residuos, diagnóstico del Jacobiano, validación.
- **Estado final:** Zona observada destacada, extrapolación desaturada y ficha de diagnóstico.

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
