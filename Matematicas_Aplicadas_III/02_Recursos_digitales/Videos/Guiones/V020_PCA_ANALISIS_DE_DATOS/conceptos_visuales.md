# Conceptos visuales — V020 — Encontrar la dirección que organiza los datos

Una misma nube (Conjunto 1, 180×2) sostiene las escenas 1 a 7. Las escenas 8 y 9 cambian de conjunto con tarjetas explícitas (Conjunto 2, 240×4; Conjunto 3, 300×2) y no reutilizan ninguna cifra del Conjunto 1.

## Código visual persistente

- Puntos de datos: gris azulado `#596C80`.
- Primera componente principal y proyecciones: azul `#2463A6`.
- Información perdida (segmentos perpendiculares) y puntos sobre el umbral: rojo `#C62828`.
- Sombras, varianzas proyectadas y ruta de covarianza: naranja `#C15A28`.
- Correlación, ruta SVD y curva wᵀSw: verde `#0C8A73`.
- Umbral de Mahalanobis: morado `#744FBA`.
- Tarjetas de conjunto: blancas con borde gris, siempre arriba a la izquierda.

## Escena 1 — La nube tiene una dirección favorita

- **Ancla de voz:** «Podríamos escoger el eje horizontal» (inicio provisional 0:00; voz ≈ 38 s).
- **Objetos:** 180 puntos, tres rectas candidatas, sombras proyectadas, tres barras de varianza.
- **Ejes y rangos:** x₁ de −3.5 a 5; x₂ de −5 a 2.5, misma escala.
- **Colores y roles:** puntos gris azulado; direcciones candidatas en gris; sombras naranja; barras naranja.
- **Texto en pantalla, en orden:** 1) «Conjunto 1 · 180 observaciones · semilla 14»; 2) «0°: 2.232»; 3) «90°: 1.336»; 4) «36.5°: 3.319».
- **Datos verificados:** Conjunto 1 (Cuaderno 11): semilla 14, 180×2. Varianza proyectada uᵀSu: 2.232 en 0°, 1.336 en 90°, 3.319 en 36.5°.
- **Estado final:** Nube con tres direcciones y sus tres varianzas proyectadas, sin destacar ninguna.

## Escena 2 — Primero, el centro; después, la variación conjunta

- **Ancla de voz:** «Centrar significa restar a cada columna su media» (inicio provisional 0:38; voz ≈ 40 s).
- **Objetos:** nube, punto media, vector de traslación, matriz S.
- **Ejes y rangos:** tras centrar: x₁ de −4 a 4; x₂ de −3.5 a 3.
- **Colores y roles:** media en negro; diagonal de S en azul, fuera de la diagonal en naranja.
- **Texto en pantalla, en orden:** 1) «media = (0.8895, −1.0262)»; 2) «S = Xcᵀ Xc / (m − 1)»; 3) entradas de S.
- **Datos verificados:** Media (0.8895, −1.0262). S=Xcᵀ·Xc/(m−1)=[[2.2321, 1.4687],[1.4687, 1.3357]], m=180.
- **Estado final:** Nube centrada en el origen y S con sus cuatro entradas.

## Escena 3 — Correlación: la asociación en una escala común

- **Ancla de voz:** «Si cambiamos una variable de metros a milímetros» (inicio provisional 1:18; voz ≈ 38 s).
- **Objetos:** nube, dos versiones de S, valor de ρ.
- **Ejes y rangos:** x₁ en unidades originales de −4 a 4 y luego de −4000 a 4000; x₂ de −3.5 a 3.
- **Colores y roles:** los de la escena 2; ρ en verde.
- **Texto en pantalla, en orden:** 1) «x₁ × 1000»; 2) S antes y después; 3) «ρ ≈ 0.8506 en ambos casos».
- **Datos verificados:** ρ=s₁₂/(s₁s₂)≈0.8506. Tras multiplicar x₁ por 1000: S=[[2.232×10⁶, 1468.7],[1468.7, 1.336]], ρ≈0.8506.
- **Estado final:** Nube reescalada, dos matrices S y ρ ≈ 0.8506 sin cambio; se vuelve a las unidades originales.

## Escena 4 — De la pregunta geométrica a un problema de máximo

- **Ancla de voz:** «Tomemos una dirección unitaria» (inicio provisional 1:56; voz ≈ 46 s).
- **Objetos:** nube, elipse de covarianza, vector unitario giratorio, curva wᵀSw(θ).
- **Ejes y rangos:** nube como en la escena 2; curva con θ de 0° a 180° y wᵀSw de 0 a 3.5.
- **Colores y roles:** PC1 azul; elipse gris; curva wᵀSw verde con su máximo marcado en azul.
- **Texto en pantalla, en orden:** 1) «wᵀSw»; 2) «max wᵀSw sujeto a wᵀw = 1»; 3) «Sw = λw»; 4) «λ₁ ≈ 3.3194 · PC1 a 36.5°».
- **Datos verificados:** max wᵀSw sujeto a wᵀw=1; Lagrange: Sw=λw. λ₁≈3.3194, λ₂≈0.2483; PC1≈±(0.8037, 0.5950), a 36.5° del eje x₁.
- **Estado final:** Vector unitario fijo en PC1 sobre la elipse y la ecuación Sw = λw.

## Escena 5 — La dirección principal y lo que conserva

- **Ancla de voz:** «la primera componente explica aproximadamente el noventa y tres por ciento» (inicio provisional 2:41; voz ≈ 51 s).
- **Objetos:** nube, recta PC1, puntos proyectados, segmentos perpendiculares.
- **Ejes y rangos:** los de la escena 2.
- **Colores y roles:** proyecciones azul; segmentos perpendiculares rojo.
- **Texto en pantalla, en orden:** 1) «varianza explicada: 93.04 %»; 2) «error relativo de reconstrucción: 0.2638»; 3) «e_rel² = 1 − PVE₁».
- **Datos verificados:** PVE=(0.9304, 0.0696). Error relativo de Frobenius de rango 1: e_rel≈0.2638=√(1−0.9304), es decir e_rel²=1−PVE₁.
- **Estado final:** Proyecciones sobre PC1, segmentos perpendiculares y las dos cifras con su identidad.

## Escena 6 — La SVD llega a la misma dirección desde los datos

- **Ancla de voz:** «Hay otra ruta para obtener las componentes» (inicio provisional 3:32; voz ≈ 58 s).
- **Objetos:** dos diagramas de ruta, vector PC1 doble, tabla de σ y λ.
- **Ejes y rangos:** sin ejes nuevos.
- **Colores y roles:** ruta de covarianza en naranja, ruta SVD en verde, PC1 azul.
- **Texto en pantalla, en orden:** 1) «S = Xcᵀ Xc / (m − 1)»; 2) «Xc = UΣVᵀ»; 3) «σᵢ² / (m − 1) = λᵢ»; 4) «κ(S) = κ(Xc)²»; 5) «signo arbitrario».
- **Datos verificados:** S=Xcᵀ·Xc/(m−1) → Sw=λw; Xc=UΣVᵀ → columnas de V. σᵢ=√((m−1)λᵢ): σ≈24.38 y 6.67 (m−1=179). κ(Xc)≈3.656, κ(S)≈13.37=κ(Xc)².
- **Estado final:** Las dos rutas apuntan al mismo PC1 con la nota «signo arbitrario».

## Escena 7 — Centrar no es lo mismo que estandarizar

- **Ancla de voz:** «Centrar elimina la media» (inicio provisional 4:30; voz ≈ 48 s).
- **Objetos:** dos nubes, dos vectores PC1, dos pares de proporciones.
- **Ejes y rangos:** centrado: −4 a 4 en ambos ejes; estandarizado: −3 a 3 en ambos ejes.
- **Colores y roles:** PC1 azul en ambos paneles; nube estandarizada en gris más claro.
- **Texto en pantalla, en orden:** 1) «centrado: 93.04 % · 6.96 %»; 2) «estandarizado: 92.53 % · 7.47 %»; 3) «en 2D: PC1 = (0.7071, 0.7071)».
- **Datos verificados:** Centrado: λ≈(3.3194, 0.2483), PVE=(93.04 %, 6.96 %). Estandarizado (matriz de correlación): PVE=((1+ρ)/2, (1−ρ)/2)=(92.53 %, 7.47 %); PC1=(0.7071, 0.7071) para cualquier ρ.
- **Estado final:** Dos nubes con sus PC1 (36.5° y 45°) y sus proporciones.

## Escena 8 — Un segundo conjunto para reducir dimensión sin fugas

- **Ancla de voz:** «Ahora pasamos a un segundo conjunto de datos» (inicio provisional 5:18; voz ≈ 38 s).
- **Objetos:** tarjeta de conjunto, tres bloques de partición, flechas de ajuste y transformación, dos barras de varianza.
- **Ejes y rangos:** barras de 0 a 0.5.
- **Colores y roles:** entrenamiento gris, validación naranja, prueba negro; flechas de ajuste solo desde entrenamiento en azul.
- **Texto en pantalla, en orden:** 1) «Conjunto 2 · 240×4 · semilla 120»; 2) «144 / 48 / 48»; 3) «ajustar solo con entrenamiento»; 4) «0.3893 · 0.2724 (acumulado 0.6616)».
- **Datos verificados:** Conjunto 2 (Cuaderno 11): semilla 120, 240×4; partición 144/48/48 con random_state=12; StandardScaler y PCA de dos componentes ajustados solo en entrenamiento; varianza explicada en entrenamiento (0.3893, 0.2724), acumulada 0.6616.
- **Estado final:** Flujo entrenamiento → transformación → validación y prueba, con las barras de varianza.

## Escena 9 — Una componente no es una explicación causal

- **Ancla de voz:** «La distancia de Mahalanobis mide» (inicio provisional 5:57; voz ≈ 19 s).
- **Objetos:** nube de 300 puntos, elipses de D², elipse del umbral, tres puntos destacados, nota de supuestos.
- **Ejes y rangos:** x₁ de −6 a 6; x₂ de −3 a 3.5, misma escala.
- **Colores y roles:** puntos gris; elipses gris; umbral morado; puntos sobre el umbral rojos.
- **Texto en pantalla, en orden:** 1) «Conjunto 3 · 300×2 · semilla 11»; 2) «D² = (x − x̄)ᵀ S⁻¹ (x − x̄)»; 3) «umbral χ²₂ (99 %) = 9.210»; 4) «3 de 300»; 5) «aproximado bajo normalidad multivariada»; 6) frase final.
- **Datos verificados:** Conjunto 3 (Cuaderno 11): semilla 11, 300×2, Σ generadora [[4,1.6],[1.6,1]]. D²=(x−x̄)ᵀS⁻¹(x−x̄); umbral χ²₂ al 99 %: 9.210; 3 de 300 observaciones lo superan (D² máximo 13.54). PVE de este conjunto ≈93.16 %, distinta de la del Conjunto 1.
- **Estado final:** Nube con elipses, tres puntos sobre el umbral y la frase «una componente es una dirección de variación, no una causa».

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
