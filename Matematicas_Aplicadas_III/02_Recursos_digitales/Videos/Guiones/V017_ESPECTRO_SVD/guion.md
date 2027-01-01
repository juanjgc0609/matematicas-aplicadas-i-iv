# V017 — Las direcciones que una matriz prefiere

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U2  
**ID curricular:** `VID-MAIII-U2-02`  
**Resultado de aprendizaje:** RA4  
**Cuadernos:** Cuaderno 6 — Valores propios y diagonalización; Cuaderno 7 — Diagonalización ortogonal y descomposición en valores singulares; Cuaderno 8 — Cálculo numérico de valores propios y discos de Gershgorin  
**Laboratorio:** Laboratorio 3 — Problemas inversos, regularización y PCA (apoyo transversal: usa la SVD en la deconvolución y en el monitoreo con PCA)  
**Entregas:** Entrega 5 — Valores propios, diagonalización y SVD  
**Simuladores:** `simulador_espectro_iterativo.html`; `simulador_espectro_svd.html`; `simulador_valores_propios_numericos.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 910 palabras; 6,28 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Cuando una matriz transforma el espacio, ¿hay direcciones que permanecen alineadas? ¿Qué revelan esas direcciones sobre la dinámica de una transformación, la geometría de una forma cuadrática o la compresión de una imagen?

## Propósito didáctico

Que el estudiante interprete valores y vectores propios como modos de una transformación, reconozca cuándo una matriz se diagonaliza y cuándo no, lea los ejes de una forma cuadrática con el teorema espectral, use la descomposición en valores singulares para matrices rectangulares y aproximaciones de bajo rango, y distinga las preguntas que responden Gershgorin, el método de potencias, la iteración inversa y la iteración QR.

## Escena 1 — Una dirección que no cambia de rumbo

**Narración**

Dibuja un círculo y aplica una transformación lineal. En general, cada vector cambia de longitud y dirección. Pero, para muchas matrices, hay algunas direcciones especiales: después de transformarse, siguen sobre la misma recta que antes.

No quedan necesariamente del mismo tamaño. Pueden crecer, encogerse o incluso invertir su sentido. Lo que conservan es la dirección como línea. Esas direcciones especiales permiten descubrir cómo actúa la matriz por dentro.

En lugar de mirar todas las flechas al mismo tiempo, vamos a buscar las pocas que cuentan la estructura de la transformación.

**Dirección visual**

Usar A=[[3,1],[1,2]] del Cuaderno 6. Transformar el círculo unitario en una elipse y mantener visibles los dos ejes propios. Rotular valores propios aproximados 1.382 y 3.618. La matriz es simétrica y definida positiva; no generalizar esta geometría a cualquier matriz.

Los semiejes de la elipse miden 3.618 y 1.382.

**Formulación y datos en pantalla**

A=[[3,1],[1,2]] (Cuaderno 06): simétrica y definida positiva; λ=(5±√5)/2≈1.382 y 3.618; la imagen del círculo unitario es una elipse de semiejes 3.618 y 1.382 orientados según los vectores propios.

**Qué debe comprenderse**

Que algunas direcciones conservan su recta de acción bajo la transformación.

**Fidelidad**

La geometría de ejes ortogonales vale para esta matriz simétrica; no todas las matrices tienen direcciones invariantes reales (una rotación no tiene ninguna).

## Escena 2 — Valores propios: modos que solo se escalan

**Narración**

La condición matemática es que A por un vector uve sea igual a un número lambda por ese mismo vector. El vector no cambia de línea de acción; el número lambda indica cuánto se escala y con qué signo.

Para la matriz del ejemplo, aparecen dos direcciones ortogonales. Una se escala por aproximadamente uno coma tres ocho dos; la otra por tres coma seis uno ocho. Si repetimos la transformación, cada componente se multiplica una y otra vez por su valor propio. Una dirección puede dominar mientras la otra se vuelve relativamente pequeña.

Aquí aparece la idea de modo: una estructura que evoluciona con un factor propio cuando la matriz se aplica repetidamente.

**Dirección visual**

Mostrar `Av=λv` después de la intuición. Descomponer un vector inicial en los dos ejes propios y aplicar A sucesivamente. La escena debe mostrar el crecimiento relativo de los modos, no sugerir que cualquier vector sea un vector propio.

**Formulación y datos en pantalla**

Av=λv. v₁≈(0.526,−0.851) con λ₁≈1.382; v₂≈(0.851,0.526) con λ₂≈3.618. x₀=(1,0)=0.526v₁+0.851v₂. A x₀=(3,1), A²x₀=(10,5), A³x₀=(35,20); componentes 0.526·1.382ᵏ y 0.851·3.618ᵏ: para k=3, 1.388 y 40.29.

**Qué debe comprenderse**

Que cada componente evoluciona con su propio factor y que el modo mayor domina al iterar.

**Fidelidad**

No se sugiere que cualquier vector sea propio; el alineamiento es asintótico.

## Escena 3 — Diagonalizar es cambiar a coordenadas que desacoplan

**Narración**

Si una matriz tiene suficientes vectores propios linealmente independientes, podemos colocarlos como columnas de una matriz, que llamaremos equis mayúscula. En esas coordenadas, la transformación queda representada por una matriz diagonal: cada componente se escala por separado.

Eso es diagonalizar. No hemos cambiado la transformación; hemos cambiado la manera de describirla para que sus direcciones independientes queden separadas.

Pero hay una advertencia. No toda matriz tiene suficientes vectores propios. El ejemplo más pequeño del cuaderno tiene un valor propio repetido, pero solo una dirección propia independiente. Su multiplicidad algebraica es dos y la geométrica es uno: no puede diagonalizarse.

**Dirección visual**

Animar la base original hacia la base propia y mostrar `A=XΛX⁻¹`. Después, introducir la matriz defectiva `[[0,1],[0,0]]`: dos raíces iguales del polinomio característico, una sola dirección propia. No representar la diagonalización como si siempre existiera.

**Formulación y datos en pantalla**

A=XΛX⁻¹ con X=[v₁ v₂], Λ=diag(1.382, 3.618). N=[[0,1],[0,0]]: polinomio característico λ²; multiplicidad algebraica 2 y geométrica 1 (solo span{(1,0)}).

**Qué debe comprenderse**

Que diagonalizar exige suficientes vectores propios independientes y no siempre es posible.

**Fidelidad**

La diagonalización no se presenta como universal.

## Escena 4 — Las formas cuadráticas también tienen ejes

**Narración**

Una forma cuadrática asigna un número a cada vector mediante equis transpuesta por A por equis, con A simétrica. Su superficie puede contener términos cruzados, como equis por ye, que hacen menos evidente su orientación.

El teorema espectral permite rotar las coordenadas hacia los ejes propios. En la nueva base, los términos cruzados desaparecen y la forma queda como una suma de cuadrados ponderados por los valores propios.

En el círculo unitario, el valor mínimo de esa forma es el menor valor propio y el máximo es el mayor. La matriz no solo tiene direcciones especiales: esas direcciones marcan los extremos geométricos de la forma.

**Dirección visual**

Mostrar una superficie inclinada con términos cruzados; rotar a ejes principales y revelar la forma canónica. En el círculo unitario, mover un punto y desplegar el valor de q(x); los extremos se alcanzan sobre los ejes propios. Mostrar los supuestos: matriz real simétrica y vector unitario.

**Formulación y datos en pantalla**

q(x,y)=[x y]A[x y]ᵀ=3x²+2xy+2y²; en coordenadas propias q=3.618u²+1.382v². En el círculo unitario: mínimo 1.382 y máximo 3.618, alcanzados en v₁ y v₂ (eje de v₂ a 31.7° del eje x).

**Qué debe comprenderse**

Que en la base propia la forma es una suma ponderada de cuadrados y que sus extremos en el círculo unitario son los valores propios.

**Fidelidad**

Supuestos visibles: matriz real simétrica y vector unitario.

## Escena 5 — Cuando entrada y salida no tienen la misma dimensión

**Narración**

Los valores propios necesitan una matriz cuadrada. Pero muchas transformaciones útiles llevan un espacio de una dimensión a otro: una imagen se representa como matriz, una tabla puede tener más filas que columnas y un conjunto de mediciones puede tener otra cantidad de salidas que de parámetros.

Para esas matrices generales tenemos la descomposición en valores singulares, conocida por su sigla en inglés, ese uve de. Una matriz A puede escribirse como U por Sigma por V transpuesta. V organiza las direcciones de entrada, Sigma indica cuánto se estira cada dirección y U organiza las direcciones de salida.

La imagen geométrica es un círculo que se convierte en una elipse —o, en dimensiones mayores, en un elipsoide, posiblemente aplanado, dentro del espacio de salida—. Las longitudes de sus semiejes son los valores singulares.

**Dirección visual**

Usar simulador_espectro_svd.html con su matriz por defecto [[1.3,0.5],[−0.2,0.8]] (valores propios complejos 1.05±0.194i, sin direcciones propias reales; valores singulares 1.398 y 0.815): el círculo unitario se convierte en una elipse de semiejes σ₁ y σ₂. Después pasar a la matriz rectangular 3×2 [[1,1],[1,0],[1,−1]] de V016, cuyos valores singulares son √3≈1.732 y √2≈1.414: el círculo de R² se convierte en una elipse plana dentro de R³. Separar los papeles de U, Sigma y V; no confundir valores singulares con valores propios de una matriz no simétrica.

**Formulación y datos en pantalla**

A=UΣVᵀ. Simulador: [[1.3,0.5],[−0.2,0.8]], valores propios complejos 1.05±0.194i, valores singulares 1.398 y 0.815. Rectangular [[1,1],[1,0],[1,−1]]: σ=√3≈1.732, √2≈1.414.

**Qué debe comprenderse**

Que toda matriz real admite A = UΣVᵀ y que los semiejes de la imagen del círculo son los valores singulares.

**Fidelidad**

Los valores singulares no son valores propios de una matriz no simétrica; los semiejes (no los ejes completos) miden σᵢ.

## Escena 6 — Comprimir sin conservar todos los detalles

**Narración**

La SVD también permite aproximar una matriz por otra de rango menor. Si una imagen contiene patrones repetidos o estructura, parte de su información puede concentrarse en las primeras componentes singulares.

Al conservar solo las componentes más importantes, obtenemos una aproximación que usa menos información. Al aumentar el rango, la reconstrucción mejora y el error disminuye. No existe un número universal de componentes: depende de cuánto error podemos tolerar y de qué detalles son relevantes.

La misma idea sirve para entender factores latentes en una matriz de calificaciones, pero los datos faltantes requieren decisiones adicionales. Una aproximación matemática no debe confundirse con una recomendación real ni con una explicación causal.

**Dirección visual**

Mostrar la matriz sintética M de 36×28 del Cuaderno 07 (semilla 21, dos patrones de rango 1 más ruido 0.04) y sus reconstrucciones de rango 1, 2 y 3: error relativo de Frobenius 0.270, 0.066 y 0.062; energía retenida 92.7 %, 99.57 % y 99.62 % (σ≈16.82, 4.58, 0.40, …). En paralelo, la matriz de calificaciones R=[[5,4,1,·],[5,5,·,1],[·,1,5,4]] centrada por fila, con las celdas faltantes marcadas (σ≈4.28, 2.60, 1.70). Rotular la imputación cero como decisión didáctica específica del cuaderno, no como regla general de recomendación.

**Formulación y datos en pantalla**

M=UΣVᵀ ≈ U_kΣ_kV_kᵀ. σ(M)≈16.82, 4.58, 0.40, … Rango 1, 2, 3: error relativo de Frobenius 0.270, 0.066, 0.062; energía retenida 92.7 %, 99.57 %, 99.62 %. R=[[5,4,1,·],[5,5,·,1],[·,1,5,4]] centrada por fila (medias 3.33, 3.67, 3.33), faltantes imputados con 0 tras centrar; σ≈4.28, 2.60, 1.70.

**Qué debe comprenderse**

Que truncar la SVD da la mejor aproximación de rango k y que el número de componentes depende del error tolerable.

**Fidelidad**

La imputación cero es una decisión didáctica del Cuaderno 07; la SVD no hace recomendaciones reales ni descubre causas.

## Escena 7 — Localizar el espectro y aproximar la dirección dominante

**Narración**

Los discos de Gershgorin permiten localizar regiones donde deben estar los valores propios. El método de potencias busca una dirección dominante; una vez que tenemos una dirección aproximada, el cociente de Rayleigh ofrece una estimación del valor propio asociado. Para las matrices simétricas del ejemplo, esa estimación es real y queda entre los extremos espectrales.

**Dirección visual**

Primer acto: los discos de Gershgorin de la tridiagonal simétrica del Cuaderno 08 encuadran el espectro en el plano complejo. Segundo acto: una dirección de potencia se alinea con el modo dominante y el cociente de Rayleigh actualiza λ en un contador. No convertir la escena en un catálogo: un objeto por acto.

**Formulación y datos en pantalla**

T=[[4,1,0],[1,3,1],[0,1,2]]; discos con centros 4, 3, 2 y radios 1, 2, 1; espectro 3−√3≈1.268, 3, 3+√3≈4.732. Potencias desde x₀=(1,1,1)/√3: ρ=4.6271 (k=1), 4.6941 (k=2), 4.7296 (k=5), 4.7320 (k=10); residuo ≤10⁻¹⁰ en k=50.

**Qué debe comprenderse**

Que Gershgorin localiza, potencias encuentra la dirección dominante y Rayleigh estima su valor propio.

**Fidelidad**

Rayleigh real y entre los extremos espectrales por ser T simétrica; la convergencia se certifica con el residuo propio.

## Escena 8 — Iteración inversa y QR: cada método con sus condiciones

**Narración**

Si buscamos un valor propio cercano a un número mu, pero sin tomar mu exactamente igual al valor propio, la iteración inversa con desplazamiento resuelve, en cada paso, el sistema A menos mu por la identidad, aplicado a ye, igual a equis, y normaliza el resultado. Elegir mu cerca del valor buscado hace que la dirección asociada se amplifique, aunque el sistema debe seguir siendo resoluble. No hace falta formar la inversa explícita. La iteración QR, por su parte, aplica factorizaciones sucesivas: para la matriz simétrica del cuaderno, la forma tiende a ser diagonal; para una matriz real general, el objetivo es una forma de Schur real, que puede conservar bloques dos por dos.

Cada método tiene una pregunta y unas condiciones. Comprobamos el resultado con el residuo propio, no solo contando iteraciones.

**Dirección visual**

Tercer acto: una iteración inversa con desplazamiento muestra el sistema (A−μI)y=x cerca del valor propio buscado, con el factor de amplificación de cada modo. Cuarto acto: QR sobre la tridiagonal simétrica del cuaderno converge a diagonal, mientras una tarjeta separada muestra que para matrices reales generales la forma de Schur puede ser cuasi triangular con bloques 2×2. Cerrar con ‖Av−λv‖. No mostrar A⁻¹ explícita ni prometer diagonalización universal.

**Formulación y datos en pantalla**

Iteración inversa: μ=2.2, x₀=(1,0.5,1) normalizado; factores 1/|λ−μ| = 1.073, 1.25, 0.395 (convergencia lenta porque μ casi equidista de 1.268 y 3); converge a λ=3 en 161 iteraciones. QR sin desplazamiento: tras 12 pasos diag(Aₖ)≈(4.732044, 3.000007, 1.267949), diferencia espectral 9.4×10⁻⁶. Verificación: ‖Av−λv‖.

**Qué debe comprenderse**

Que cada método responde una pregunta distinta bajo hipótesis propias y que el residuo propio certifica el resultado.

**Fidelidad**

μ aproxima pero no coincide con un valor propio; no se forma la inversa. QR conduce a diagonal en este caso simétrico; para matrices reales generales la forma de Schur real puede conservar bloques 2×2.

## Escena 9 — De la estructura a la aplicación

**Narración**

En la Entrega cinco y en los cuadernos de la unidad vas a comparar diagonalización, valores singulares y aproximaciones de bajo rango. En el siguiente bloque, las mismas ideas espectrales volverán a aparecer con otra pregunta: ¿qué ocurre cuando queremos invertir una transformación que casi elimina ciertas direcciones?

Primero aprendimos a reconocer los modos de una matriz. Ahora veremos por qué esos modos pueden hacer que recuperar información sea un problema delicado.

**Dirección visual**

Cerrar con los treinta valores singulares σ=geomspace(1, 0.01, 30) del Cuaderno 09 en escala logarítmica. Los mayores permanecen visibles; los pequeños se atenúan. La transición prepara el problema inverso de V018, sin adelantar la explicación de Tikhonov.

**Formulación y datos en pantalla**

σ=geomspace(1, 0.01, 30) del Cuaderno 09: σ₁=1, σ₂≈0.853, …, σ₃₀=0.01.

**Qué debe comprenderse**

Que los modos débiles son los que harán delicada la inversión.

**Fidelidad**

No se adelanta la regularización de Tikhonov.

## Notas de fidelidad y límites

- Para A=[[3,1],[1,2]] (Cuaderno 06), los valores propios son (5±√5)/2 ≈ 1.381966 y 3.618034, con vectores propios ortonormales ≈(0.5257,−0.8507) y (0.8507,0.5257).
- No toda matriz real tiene direcciones invariantes reales: una rotación del plano distinta de 0° y 180° no tiene ninguna.
- La diagonalización general requiere n vectores propios linealmente independientes. `N=[[0,1],[0,0]]` tiene multiplicidad algebraica 2 y geométrica 1.
- El teorema espectral citado corresponde a matrices reales simétricas; sus vectores propios pueden elegirse ortonormales.
- La SVD se aplica a matrices rectangulares y no debe confundirse con la diagonalización de una matriz cuadrada simétrica. Los semiejes de la imagen de la esfera unitaria miden σᵢ; si la matriz tiene más columnas que filas o rango deficiente, el elipsoide imagen es sólido o aplanado.
- Cuaderno 07: matriz sintética M de 36×28 (semilla 21) para la aproximación de bajo rango; la imagen real de 200×171 del cuaderno no se usa en el video. La matriz de calificaciones usa imputación cero tras centrar por fila, decisión didáctica del cuaderno.
- Cuaderno 08: `T=[[4,1,0],[1,3,1],[0,1,2]]`, valores propios ≈1.267949, 3 y 4.732051; discos de centros 4, 3, 2 y radios 1, 2, 1. Potencias desde (1,1,1)/√3: 50 iteraciones hasta residuo ≤10⁻¹⁰. Iteración inversa con μ=2.2 desde (1,0.5,1): 161 iteraciones hasta λ=3. QR sin desplazamiento, 12 pasos: diferencia espectral 9.4×10⁻⁶.
- Para matrices reales generales, QR se relaciona con la forma de Schur real, no con una diagonalización garantizada.
- La escena 7 original se dividió en dos (escenas 7 y 8) para equilibrar la duración de la voz; el episodio tiene nueve escenas.

### Duración orientativa

La narración suma 910 palabras: 6,28 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
