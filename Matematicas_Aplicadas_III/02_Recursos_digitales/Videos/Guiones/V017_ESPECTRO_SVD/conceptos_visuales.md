# Conceptos visuales — V017 — Las direcciones que una matriz prefiere

Un mismo objeto guía la primera mitad: el círculo unitario y su imagen bajo A=[[3,1],[1,2]]. La segunda mitad cambia de objeto en cada escena (matriz rectangular, mapas de calor, plano complejo) y lo anuncia con un rótulo.

## Código visual persistente

- Dirección propia o singular dominante (λ ≈ 3.618, σ₁): azul `#2463A6`.
- Dirección propia menor (λ ≈ 1.382) y direcciones de entrada V: verde `#0C8A73`.
- Objetos defectivos y tarjeta de Schur: morado `#744FBA`.
- Desplazamiento μ y puntos móviles: naranja `#C15A28`.
- Círculo unitario, flechas y discos de Gershgorin: gris `#8A97A6`.

## Escena 1 — Una dirección que no cambia de rumbo

- **Ancla de voz:** «Dibuja un círculo y aplica una transformación lineal» (inicio provisional 0:00; voz ≈ 37 s).
- **Objetos:** círculo unitario, 16 flechas radiales, elipse imagen, dos ejes propios.
- **Ejes y rangos:** x e y de −4 a 4, misma escala.
- **Colores y roles:** círculo y flechas en gris; eje del valor propio 3.618 en azul; eje del valor propio 1.382 en verde.
- **Texto en pantalla, en orden:** 1) «A = [[3,1],[1,2]]»; 2) «λ ≈ 3.618» y «λ ≈ 1.382» sobre cada eje.
- **Datos verificados:** A=[[3,1],[1,2]] (Cuaderno 06): simétrica y definida positiva; λ=(5±√5)/2≈1.382 y 3.618; la imagen del círculo unitario es una elipse de semiejes 3.618 y 1.382 orientados según los vectores propios.
- **Estado final:** Círculo, elipse y dos ejes propios resaltados.

## Escena 2 — Valores propios: modos que solo se escalan

- **Ancla de voz:** «Para la matriz del ejemplo, aparecen dos direcciones ortogonales» (inicio provisional 0:37; voz ≈ 47 s).
- **Objetos:** ejes propios, x₀ y sus dos componentes, iterados A x₀, A²x₀, A³x₀.
- **Ejes y rangos:** x de −2 a 40, y de −2 a 25 (escala ajustada al alejar la cámara).
- **Colores y roles:** componente sobre v₂ en azul, componente sobre v₁ en verde, iterados en gris.
- **Texto en pantalla, en orden:** 1) «Av = λv»; 2) «x₀ = 0.526 v₁ + 0.851 v₂»; 3) tabla k = 0…3.
- **Datos verificados:** Av=λv. v₁≈(0.526,−0.851) con λ₁≈1.382; v₂≈(0.851,0.526) con λ₂≈3.618. x₀=(1,0)=0.526v₁+0.851v₂. A x₀=(3,1), A²x₀=(10,5), A³x₀=(35,20); componentes 0.526·1.382ᵏ y 0.851·3.618ᵏ: para k=3, 1.388 y 40.29.
- **Estado final:** Vector A³x₀ casi alineado con el eje de 3.618 y tabla de componentes.

## Escena 3 — Diagonalizar es cambiar a coordenadas que desacoplan

- **Ancla de voz:** «Eso es diagonalizar» (inicio provisional 1:24; voz ≈ 41 s).
- **Objetos:** cuadrícula canónica, cuadrícula propia, matriz N, recta propia de N.
- **Ejes y rangos:** x e y de −3 a 3.
- **Colores y roles:** base propia azul y verde; N y su recta en morado.
- **Texto en pantalla, en orden:** 1) «A = XΛX⁻¹»; 2) «N = [[0,1],[0,0]]»; 3) «alg. 2 · geom. 1»; 4) «no diagonalizable».
- **Datos verificados:** A=XΛX⁻¹ con X=[v₁ v₂], Λ=diag(1.382, 3.618). N=[[0,1],[0,0]]: polinomio característico λ²; multiplicidad algebraica 2 y geométrica 1 (solo span{(1,0)}).
- **Estado final:** Base propia de A y la matriz N con una sola dirección propia.

## Escena 4 — Las formas cuadráticas también tienen ejes

- **Ancla de voz:** «Una forma cuadrática asigna» (inicio provisional 2:05; voz ≈ 43 s).
- **Objetos:** superficie cuadrática, ejes propios, punto móvil en el círculo, curva q(θ).
- **Ejes y rangos:** x, y de −1.5 a 1.5; z de 0 a 8; gráfica q(θ) con θ de 0° a 360° y q de 0 a 4.
- **Colores y roles:** superficie en degradado gris-azul; eje mínimo verde, eje máximo azul; punto móvil naranja.
- **Texto en pantalla, en orden:** 1) «q = 3x² + 2xy + 2y²»; 2) «q = 3.618u² + 1.382v²»; 3) «mín 1.382 · máx 3.618».
- **Datos verificados:** q(x,y)=[x y]A[x y]ᵀ=3x²+2xy+2y²; en coordenadas propias q=3.618u²+1.382v². En el círculo unitario: mínimo 1.382 y máximo 3.618, alcanzados en v₁ y v₂ (eje de v₂ a 31.7° del eje x).
- **Estado final:** Forma canónica escrita y extremos marcados sobre los ejes propios.

## Escena 5 — Cuando entrada y salida no tienen la misma dimensión

- **Ancla de voz:** «Los valores propios necesitan una matriz cuadrada» (inicio provisional 2:48; voz ≈ 55 s).
- **Objetos:** círculo unitario, imágenes intermedias tras Vᵀ y Σ, elipse final, elipse plana en R³.
- **Ejes y rangos:** 2D: −2 a 2 en ambos ejes; 3D: −2 a 2 en cada eje.
- **Colores y roles:** direcciones de entrada (V) en verde, de salida (U) en azul, Σ en gris.
- **Texto en pantalla, en orden:** 1) «A = UΣVᵀ»; 2) «Vᵀ: rota»; 3) «Σ: estira»; 4) «U: rota a la salida»; 5) «semiejes = σ₁, σ₂».
- **Datos verificados:** A=UΣVᵀ. Simulador: [[1.3,0.5],[−0.2,0.8]], valores propios complejos 1.05±0.194i, valores singulares 1.398 y 0.815. Rectangular [[1,1],[1,0],[1,−1]]: σ=√3≈1.732, √2≈1.414.
- **Estado final:** Elipse con semiejes σ₁ y σ₂ rotulados, en 2D y en R³.

## Escena 6 — Comprimir sin conservar todos los detalles

- **Ancla de voz:** «aproximar una matriz por otra de rango menor» (inicio provisional 3:43; voz ≈ 46 s).
- **Objetos:** cuatro mapas de calor, barras de energía, matriz de calificaciones.
- **Ejes y rangos:** mapas de calor 36×28 con escala de color común de −1.5 a 1.5.
- **Colores y roles:** mapas en paleta divergente azul-rojo; celdas faltantes con trama gris.
- **Texto en pantalla, en orden:** 1) «rango 1 · 2 · 3»; 2) errores y energías; 3) «faltantes: imputación cero (decisión didáctica)».
- **Datos verificados:** M=UΣVᵀ ≈ U_kΣ_kV_kᵀ. σ(M)≈16.82, 4.58, 0.40, … Rango 1, 2, 3: error relativo de Frobenius 0.270, 0.066, 0.062; energía retenida 92.7 %, 99.57 %, 99.62 %. R=[[5,4,1,·],[5,5,·,1],[·,1,5,4]] centrada por fila (medias 3.33, 3.67, 3.33), faltantes imputados con 0 tras centrar; σ≈4.28, 2.60, 1.70.
- **Estado final:** Cuatro mapas de calor con sus cifras y la matriz de calificaciones rotulada.

## Escena 7 — Localizar el espectro y aproximar la dirección dominante

- **Ancla de voz:** «Los discos de Gershgorin» (inicio provisional 4:29; voz ≈ 23 s).
- **Objetos:** tres discos, tres puntos espectrales sobre el eje real, vector de iteración, contador de ρ.
- **Ejes y rangos:** plano complejo: real de −0.5 a 6, imaginario de −2.5 a 2.5.
- **Colores y roles:** discos en gris translúcido; valores propios en negro; vector de potencias en azul; ρ en azul.
- **Texto en pantalla, en orden:** 1) «Gershgorin: centros 4, 3, 2 · radios 1, 2, 1»; 2) «ρ(x) = xᵀTx / xᵀx»; 3) valores de ρ por iteración.
- **Datos verificados:** T=[[4,1,0],[1,3,1],[0,1,2]]; discos con centros 4, 3, 2 y radios 1, 2, 1; espectro 3−√3≈1.268, 3, 3+√3≈4.732. Potencias desde x₀=(1,1,1)/√3: ρ=4.6271 (k=1), 4.6941 (k=2), 4.7296 (k=5), 4.7320 (k=10); residuo ≤10⁻¹⁰ en k=50.
- **Estado final:** Discos con los tres valores propios marcados y ρ ≈ 4.732.

## Escena 8 — Iteración inversa y QR: cada método con sus condiciones

- **Ancla de voz:** «la iteración inversa con desplazamiento» (inicio provisional 4:52; voz ≈ 55 s).
- **Objetos:** marca de μ, vector de iteración inversa, matriz Aₖ con entradas fuera de la diagonal que se desvanecen, tarjeta de Schur.
- **Ejes y rangos:** plano complejo como en la escena 7; gráfica semilogarítmica de la norma fuera de la diagonal de 10⁰ a 10⁻⁶ frente a 0–12 pasos.
- **Colores y roles:** μ en naranja; iteración inversa en verde; Aₖ en gris con diagonal azul; tarjeta de Schur con borde morado.
- **Texto en pantalla, en orden:** 1) «(T − μI)y = x, μ = 2.2»; 2) «1/|λ − μ| = 1.073, 1.25, 0.395»; 3) «QR: 12 pasos»; 4) «simétrica → diagonal · general → Schur real»; 5) «‖Av − λv‖».
- **Datos verificados:** Iteración inversa: μ=2.2, x₀=(1,0.5,1) normalizado; factores 1/|λ−μ| = 1.073, 1.25, 0.395 (convergencia lenta porque μ casi equidista de 1.268 y 3); converge a λ=3 en 161 iteraciones. QR sin desplazamiento: tras 12 pasos diag(Aₖ)≈(4.732044, 3.000007, 1.267949), diferencia espectral 9.4×10⁻⁶. Verificación: ‖Av−λv‖.
- **Estado final:** Aₖ casi diagonal, tarjeta de Schur real y la expresión ‖Av − λv‖.

## Escena 9 — De la estructura a la aplicación

- **Ancla de voz:** «En el siguiente bloque» (inicio provisional 5:47; voz ≈ 30 s).
- **Objetos:** 30 barras de valores singulares.
- **Ejes y rangos:** índice 1 a 30; σ en escala log₁₀ de 10⁻² a 10⁰.
- **Colores y roles:** barras azules que pasan a gris claro cuando σ < 0.1.
- **Texto en pantalla, en orden:** 1) «valores singulares»; 2) «¿Qué pasa al invertir direcciones casi borradas?».
- **Datos verificados:** σ=geomspace(1, 0.01, 30) del Cuaderno 09: σ₁=1, σ₂≈0.853, …, σ₃₀=0.01.
- **Estado final:** Barras con las pequeñas atenuadas y la pregunta «¿Qué pasa al invertir direcciones casi borradas?».

## Principios de representación

- Todo dato numérico que aparezca en pantalla procede de `verificacion_y_modelo.md` o del cuaderno citado; no se redondea más allá de lo indicado.
- Ejes, escalas y unidades (o su ausencia declarada) se rotulan siempre; ningún objeto se deforma para lograr un efecto más llamativo que el modelo.
- Cada movimiento tiene una razón matemática; se mantiene un objeto persistente por escena y un único cambio perceptible a la vez.
- Los colores de rol se conservan entre escenas; un color no cambia de significado dentro del episodio.
- Zona segura: títulos y rótulos dentro del 90 % central del cuadro (16:9, 1920×1080); subtítulos reservados en el 10 % inferior.
- Manim es la técnica por defecto para objetos matemáticos; motion graphics para rótulos y esquemas; 3D solo cuando la relación espacial lo exige.
