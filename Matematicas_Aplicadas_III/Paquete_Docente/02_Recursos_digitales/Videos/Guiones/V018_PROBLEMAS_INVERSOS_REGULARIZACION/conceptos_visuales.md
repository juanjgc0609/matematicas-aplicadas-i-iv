# Conceptos visuales — V018 — Reconstruir lo que los datos ya no distinguen

Los dos modos del operador diagonal son el objeto persistente: aparecen en la apertura, se reinterpretan como valores singulares, se filtran con λ y regresan en el cierre. Todo el episodio usa la convención λ²‖Lx‖².

## Código visual persistente

- Señal verdadera y solución: azul `#2463A6`.
- Ruido y residuo: rojo `#C62828`.
- Operador y valores singulares: gris `#8A97A6`.
- Observaciones b: naranja `#C15A28`.
- Parámetro λ: morado `#744FBA`.
- Factor de filtrado y penalización: verde `#0C8A73`.

## Escena 1 — La inversión amplifica lo que apenas se midió

- **Ancla de voz:** «la segunda queda reducida a una centésima» (inicio provisional 0:00; voz ≈ 41 s).
- **Objetos:** dos barras de entrada, bloque operador, dos barras de salida, gota de ruido, dos barras reconstruidas.
- **Ejes y rangos:** barras en escala lineal de 0 a 1.6.
- **Colores y roles:** señal verdadera azul, ruido rojo, operador gris, reconstrucción azul con exceso rojo.
- **Texto en pantalla, en orden:** 1) «A = diag(1, 0.01)»; 2) «x = [1, 1]»; 3) «ruido 0.005»; 4) «b = [1, 0.015]»; 5) «A⁻¹b = [1, 1.5]».
- **Datos verificados:** A=diag(1, 0.01); x verdadero=[1,1]; salida sin ruido [1, 0.01]; ruido η=[0, 0.005]; b=[1, 0.015]; inversión directa A⁻¹b=[1, 1.5]: el ruido 0.005 se convierte en 0.5.
- **Estado final:** Diagrama completo con la reconstrucción [1, 1.5] y el error 0.5 resaltado.

## Escena 2 — Qué hace inverso a un problema

- **Ancla de voz:** «En uno inverso» (inicio provisional 0:41; voz ≈ 46 s).
- **Objetos:** diagrama de flujo, tres tarjetas.
- **Ejes y rangos:** sin ejes.
- **Colores y roles:** estado azul, observación naranja, operador gris; tarjeta de estabilidad con borde rojo.
- **Texto en pantalla, en orden:** 1) «estado → operador → observación»; 2) «Ax ≈ b»; 3) «existencia · unicidad · estabilidad».
- **Datos verificados:** Ax ≈ b, con b = Ax + η. Hadamard: existe solución, es única, depende continuamente de los datos.
- **Estado final:** Tres tarjetas con «estabilidad» resaltada.

## Escena 3 — Los valores singulares revelan las direcciones débiles

- **Ancla de voz:** «permite ver el problema por direcciones» (inicio provisional 1:27; voz ≈ 49 s).
- **Objetos:** dos barras de σ, dos barras de reconstrucción.
- **Ejes y rangos:** σ en escala log₁₀ de 10⁻³ a 10¹; reconstrucción en escala lineal de 0 a 1.6.
- **Colores y roles:** σ en gris; señal azul; ruido rojo.
- **Texto en pantalla, en orden:** 1) «σ₁ = 1, σ₂ = 0.01»; 2) «÷ 0.01 = × 100»; 3) «1.5 ≠ 1».
- **Datos verificados:** σ₁=1, σ₂=0.01; componente débil reconstruida (0.01 + 0.005)/0.01 = 1.5 frente al valor verdadero 1.
- **Estado final:** Barra débil reconstruida en 1.5 con la parte de ruido (0.5) en rojo.

## Escena 4 — El mejor ajuste no siempre es la solución más creíble

- **Ancla de voz:** «Necesitamos introducir una preferencia adicional» (inicio provisional 2:16; voz ≈ 46 s).
- **Objetos:** función objetivo, llaves de ajuste y penalización, dos matrices L.
- **Ejes y rangos:** sin ejes.
- **Colores y roles:** término de ajuste naranja, penalización verde, λ en morado.
- **Texto en pantalla, en orden:** 1) «‖Ax − b‖²» (ajuste); 2) «λ²‖Lx‖²» (preferencia); 3) «L = I» y «L = [[−1, 1]]».
- **Datos verificados:** min_x ‖Ax−b‖₂² + λ²‖Lx‖₂². L=I penaliza ‖x‖₂; L=[[−1,1]] penaliza la diferencia x₂−x₁. Ecuaciones normales regularizadas (AᵀA+λ²LᵀL)x_λ=Aᵀb.
- **Estado final:** Función objetivo con sus dos términos y los dos ejemplos de L.

## Escena 5 — Qué hace lambda a cada dirección

- **Ancla de voz:** «un factor de filtrado» (inicio provisional 3:02; voz ≈ 62 s).
- **Objetos:** fórmula espectral, control de λ, barras de x₁ y x₂, barra de residuo, barra de norma.
- **Ejes y rangos:** solución de 0 a 1.6; residuo en escala log₁₀ de 10⁻⁴ a 10⁻¹.
- **Colores y roles:** λ morado; factor de filtrado verde; solución azul; residuo rojo.
- **Texto en pantalla, en orden:** 1) «fᵢ = σᵢ² / (σᵢ² + λ²)»; 2) «λ = 0 → (1, 1.5)»; 3) «λ = 0.005 → f₂ = 0.8 → (1.000, 1.2)»; 4) «λ = 0.02 → f₂ = 0.2 → (1.000, 0.3)»; 5) «sobre-regularizado».
- **Datos verificados:** x_λ=Σ fᵢ(uᵢᵀb/σᵢ)vᵢ, con factor de filtrado fᵢ=σᵢ²/(σᵢ²+λ²); coeficiente fᵢ/σᵢ=σᵢ/(σᵢ²+λ²). λ=0: x=(1, 1.5). λ=0.005: f₂=0.8, x_λ≈(0.999975, 1.2), ‖Ax−b‖≈0.0030. λ=0.02: f₂=0.2, x_λ≈(0.999600, 0.3), ‖Ax−b‖≈0.012.
- **Estado final:** Barras del estado λ = 0.02 con la componente débil en 0.3, marcada como sobre-regularizada.

## Escena 6 — La curva L muestra el compromiso, no una respuesta automática

- **Ancla de voz:** «construimos una curva L» (inicio provisional 4:04; voz ≈ 60 s).
- **Objetos:** nueve puntos unidos en orden de λ, marca de máxima curvatura, panel de dos criterios.
- **Ejes y rangos:** x: log₁₀‖Ax_λ−b‖ de −6 a 0; y: log₁₀‖x_λ‖ de −0.4 a 0.4, con la diferencia de escala rotulada.
- **Colores y roles:** puntos en degradado morado según λ; zona de curvatura verde; panel de criterios gris.
- **Texto en pantalla, en orden:** 1) ejes rotulados; 2) valores de λ junto a los puntos extremos; 3) «máxima curvatura ≈ 0.04»; 4) «principio de discrepancia: requiere estimar el ruido»; 5) «validación: requiere datos reservados».
- **Datos verificados:** A=diag(1,0.01), b=[1,0.015], L=I, λ=logspace(−4,0,9). log₁₀‖Ax_λ−b‖ de −5.82 a −0.30 (5.5 décadas); log₁₀‖x_λ‖ de 0.256 a −0.301 (0.56 décadas). Máxima curvatura cerca de λ≈0.04 (0.037).
- **Estado final:** Curva de nueve puntos con la zona de máxima curvatura y el panel de criterios.

## Escena 7 — Sistemas grandes y gradiente conjugado

- **Ancla de voz:** «Cuando el sistema es muy grande» (inicio provisional 5:03; voz ≈ 41 s).
- **Objetos:** contornos elípticos, dos segmentos de trayectoria, punto solución.
- **Ejes y rangos:** x₁ de −0.5 a 1.2; x₂ de −0.5 a 1.
- **Colores y roles:** contornos gris; trayectoria azul; solución verde.
- **Texto en pantalla, en orden:** 1) «A simétrica definida positiva»; 2) «2 pasos en 2D»; 3) «n = 100 · rtol = 10⁻⁸ · info = 0».
- **Datos verificados:** A=[[2,−1],[−1,2]] (simétrica definida positiva), b=(1,0): trayectoria (0,0) → (0.5,0) → (0.667,0.333)=A⁻¹b en dos pasos. Cuaderno 09: tridiagonal [−1,2,−1] de orden 100, cg con rtol=10⁻⁸, info=0.
- **Estado final:** Trayectoria completa sobre los contornos y rótulo «info = 0, residuo verificado».

## Escena 8 — Recuperar exige declarar qué estamos suponiendo

- **Ancla de voz:** «En el Cuaderno nueve y en el simulador de regularización» (inicio provisional 5:44; voz ≈ 39 s).
- **Objetos:** barras de los dos modos, capa de ruido, capa de solución regularizada, cuatro tarjetas.
- **Ejes y rangos:** barras de 0 a 1.6.
- **Colores y roles:** los de las escenas 1 y 5.
- **Texto en pantalla, en orden:** 1) «operador · penalización · λ · criterio»; 2) «simulador de regularización».
- **Datos verificados:** Decisiones: operador A, penalización L, parámetro λ, criterio de selección. simulador_regularizacion.html: controles «Regularización λ» y «Ruido en el dato débil».
- **Estado final:** Tres capas y cuatro tarjetas de decisión.

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
