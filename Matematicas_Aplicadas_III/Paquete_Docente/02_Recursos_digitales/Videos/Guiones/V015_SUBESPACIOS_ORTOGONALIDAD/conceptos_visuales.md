# Conceptos visuales — V015 — Qué información sobrevive a una transformación

El episodio trabaja con dos dominios que nunca se mezclan (entrada R³ a la izquierda, salida R² a la derecha) y luego con una escena 3D de proyección que reaparece, con los mismos datos, en V016.

## Código visual persistente

- C(A) y proyección p: azul `#2463A6`.
- C(Aᵀ) (espacio fila): verde `#0C8A73`.
- N(A) (núcleo): morado `#744FBA`.
- N(Aᵀ) (núcleo izquierdo): gris oscuro `#3D4A5A`, trazo discontinuo.
- Vector observado b: naranja `#C15A28`.
- Residuo r y residuo de ortogonalización u₂: rojo `#C62828`.
- Columnas originales y puntos de entrada: gris `#8A97A6`.

## Escena 1 — Tres dimensiones entran; una dirección sale

- **Ancla de voz:** «tres cantidades independientes» (inicio provisional 0:00; voz ≈ 40 s).
- **Objetos:** retícula de 27 puntos en R³, flechas de trayectoria, recta y = 3x en R².
- **Ejes y rangos:** R³: x₁, x₂, x₃ de −1.5 a 1.5; R²: y₁ de −6 a 6, y₂ de −16 a 16 (escala vertical comprimida y rotulada).
- **Colores y roles:** puntos de entrada en gris; imágenes y recta C(A) en azul.
- **Texto en pantalla, en orden:** 1) «entrada: R³»; 2) «salida: R²»; 3) A; 4) «imagen = recta generada por (1, 3)».
- **Datos verificados:** A=[[1,−2,−2],[3,−6,−6]]: las dos filas son proporcionales. Retícula {−1,0,1}³ (27 puntos); cada imagen es (s, 3s) con s=x₁−2x₂−2x₃ ∈ [−5, 5]; todas sobre la recta generada por (1,3).
- **Estado final:** Retícula en R³ y su imagen como segmento de la recta y = 3x en R².

## Escena 2 — Los cuatro subespacios responden preguntas distintas

- **Ancla de voz:** «hagamos cuatro preguntas» (inicio provisional 0:40; voz ≈ 64 s).
- **Objetos:** cuatro tarjetas de pregunta; recta C(A); recta N(Aᵀ); recta C(Aᵀ); plano N(A).
- **Ejes y rangos:** R³ de −2.5 a 2.5 por eje; R² de −4 a 4 por eje.
- **Colores y roles:** C(A) azul, N(Aᵀ) gris oscuro discontinuo, C(Aᵀ) verde, N(A) morado.
- **Texto en pantalla, en orden:** 1) «¿Qué salidas puede producir?» → C(A); 2) «¿Qué entradas se pierden?» → N(A); 3) «¿Qué direcciones de entrada distingue?» → C(Aᵀ); 4) «¿Qué relaciones entre salidas son redundantes?» → N(Aᵀ); 5) bases y dimensiones.
- **Datos verificados:** rango 1; C(A)=span{(1,3)} ⊂ R²; N(Aᵀ)=span{(−3,1)} ⊂ R²; C(Aᵀ)=span{(1,−2,−2)} ⊂ R³; N(A)=span{(2,1,0),(2,0,1)} ⊂ R³.
- **Estado final:** R³ con la recta C(Aᵀ) y el plano N(A); R² con las rectas C(A) y N(Aᵀ).

## Escena 3 — Rango, independencia y bases

- **Ancla de voz:** «Una base es un conjunto de direcciones suficientes» (inicio provisional 1:44; voz ≈ 39 s).
- **Objetos:** tres flechas columna, recta C(A), base resultante.
- **Ejes y rangos:** y₁ de −3 a 2, y₂ de −7 a 4, misma escala en ambos ejes.
- **Colores y roles:** columnas en gris; base en azul; columnas retiradas se desvanecen.
- **Texto en pantalla, en orden:** 1) «(−2, −6) = −2·(1, 3)»; 2) «base: {(1, 3)}»; 3) «1 + 2 = 3»; 4) «1 + 1 = 2».
- **Datos verificados:** Columnas (1,3), (−2,−6), (−2,−6); (−2,−6)=−2·(1,3); base de C(A): {(1,3)}. rango + dim N(A) = 1 + 2 = 3 columnas; rango + dim N(Aᵀ) = 1 + 1 = 2 filas.
- **Estado final:** Base {(1,3)} y las igualdades 1 + 2 = 3 y 1 + 1 = 2 visibles.

## Escena 4 — La ortogonalidad separa lo explicable de lo que queda

- **Ancla de voz:** «la parte de un vector» (inicio provisional 2:23; voz ≈ 46 s).
- **Objetos:** plano subespacio, vectores b, p y r, marca de ángulo recto.
- **Ejes y rangos:** R³ de −1 a 3 en cada eje.
- **Colores y roles:** b naranja, p azul, r rojo, plano azul translúcido.
- **Texto en pantalla, en orden:** 1) «b»; 2) «p: proyección»; 3) «r = b − p»; 4) «P = QQᵀ»; 5) «Qᵀr = 0».
- **Datos verificados:** Subespacio span{(1,1,1),(1,0,−1)}; Q con columnas (1,1,1)/√3 y (1,0,−1)/√2; b=(2,−1,2); p=QQᵀb=(1,1,1); r=b−p=(1,−2,1); Qᵀr=(0,0).
- **Estado final:** Plano, b, p y r con el ángulo recto marcado.

## Escena 5 — Construir una base ortogonal

- **Ancla de voz:** «se acercan a estar alineados» (inicio provisional 3:09; voz ≈ 44 s).
- **Objetos:** v₁, v₂, proyección de v₂, residuo u₂, arco del ángulo θ.
- **Ejes y rangos:** x de −1.2 a 1.4, y de −0.2 a 1.3, como en la celda del cuaderno.
- **Colores y roles:** v₁ y v₂ en gris; proyección en azul; u₂ en rojo.
- **Texto en pantalla, en orden:** 1) «u₂ = v₂ − proyección»; 2) «θ» y «‖u₂‖ = sin θ» con valores 0.866, 0.4226, 0.0872, 0.0175; 3) «en aritmética finita la resta pierde precisión».
- **Datos verificados:** v₁=(1,0), v₂=(cos θ, sin θ) (celda explorar_gram_schmidt del Cuaderno 03); u₂=v₂−(q₁·v₂)q₁, ‖u₂‖=sin θ: θ=60° → 0.866; 25° → 0.4226; 5° → 0.0872; 1° → 0.0175.
- **Estado final:** Vectores casi paralelos con u₂ muy corto y el rótulo de advertencia.

## Escena 6 — QR: una base ortonormal y una matriz triangular

- **Ancla de voz:** «La factorización QR expresa una matriz» (inicio provisional 3:53; voz ≈ 49 s).
- **Objetos:** matriz A, matrices Q y R, cuatro barras de ortogonalidad.
- **Ejes y rangos:** barras en escala log₁₀ de −17 a 0.
- **Colores y roles:** Q en azul, R en gris; barras: clásico rojo, modificado naranja, clásico con segunda pasada verde, Householder azul.
- **Texto en pantalla, en orden:** 1) «A = QR»; 2) «QᵀQ = I»; 3) «R triangular superior»; 4) «Läuchli, ε = 10⁻⁸»; 5) valores de las cuatro barras.
- **Datos verificados:** A=QR, QᵀQ=I, R triangular superior. Läuchli [[1,1,1],[ε,0,0],[0,ε,0],[0,0,ε]], ε=10⁻⁸: ‖QᵀQ−I‖₂ = 0.50 (Gram–Schmidt clásico), 8.2×10⁻⁹ (modificado), 3.7×10⁻¹⁷ (clásico con segunda pasada), 2.5×10⁻¹⁶ (Householder).
- **Estado final:** QR verificado y cuatro barras de pérdida de ortogonalidad.

## Escena 7 — La conexión con ajustar datos

- **Ancla de voz:** «no quepan exactamente en un modelo» (inicio provisional 4:41; voz ≈ 36 s).
- **Objetos:** plano C(A), vectores b, p, r.
- **Ejes y rangos:** R³ de −1 a 3 en cada eje.
- **Colores y roles:** mismos que la escena 4.
- **Texto en pantalla, en orden:** 1) «matriz de diseño»; 2) «observaciones»; 3) «valores predichos»; 4) «min ‖Ax − b‖₂».
- **Datos verificados:** min_x ‖Ax−b‖₂; con la matriz de diseño A=[[1,1],[1,0],[1,−1]] y b=(2,−1,2): p=(1,1,1), r=(1,−2,1) (anticipo de V016).
- **Estado final:** Plano C(A) con observaciones, predicciones y residuo.

## Escena 8 — Preparar la exploración

- **Ancla de voz:** «Antes de mover un control» (inicio provisional 5:17; voz ≈ 33 s).
- **Objetos:** cuatro tarjetas conectadas, capturas de dos simuladores.
- **Ejes y rangos:** sin ejes.
- **Colores y roles:** subespacio azul, proyección azul, residuo rojo, QR gris.
- **Texto en pantalla, en orden:** 1) «subespacio → proyección → residuo → QR»; 2) nombres de los simuladores; 3) «¿Qué información conserva la representación?».
- **Datos verificados:** simulador_subespacios.html: u=(1,0,0), v=(α,ε,ε/2). simulador_ortogonalizacion.html: A=[[1,1,1],[1,1+ε,1],[1,1,1+ε]], compara Gram–Schmidt clásico, modificado y Householder.
- **Estado final:** Cuatro piezas conectadas y la pregunta «¿Qué información conserva la representación?».

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
