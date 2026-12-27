# V015 — Qué información sobrevive a una transformación

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U1  
**ID curricular:** `VID-MAIII-U1-02`  
**Resultado de aprendizaje:** RA1; RA2  
**Cuadernos:** Cuaderno 02 (independencia y subespacios fundamentales); Cuaderno 03 (ortogonalidad, proyecciones y QR)  
**Laboratorio:** Laboratorio 2 — Proyecciones, ajuste y validación (demanda eléctrica horaria: regresión armónica con QR, validación temporal y residuos)  
**Entregas:** Entrega 2 — Subespacios, independencia y bases; Entrega 3 — Ortogonalidad, proyecciones y QR  
**Simuladores:** `simulador_subespacios.html`; `simulador_ortogonalizacion.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 863 palabras; 5,95 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Una transformación puede reducir un espacio y hacer que distintas entradas produzcan la misma salida. ¿Cómo describimos qué información conserva, qué información pierde y cómo construimos una representación estable de lo que sí permanece?

## Propósito didáctico

Que el estudiante describa una matriz por sus cuatro subespacios fundamentales, cuente dimensiones con el teorema rango-nulidad, interprete la proyección ortogonal como separación entre lo explicable y el residuo, y entienda por qué la forma de calcular una base ortonormal (Gram–Schmidt clásico, modificado o Householder) importa cuando las columnas están cerca de la dependencia.

## Escena 1 — Tres dimensiones entran; una dirección sale

**Narración**

Imagina que un sistema recibe tres cantidades independientes, pero solo entrega dos mediciones. No basta con contar entradas y salidas. Lo decisivo es saber qué direcciones del espacio puede distinguir el sistema.

En este ejemplo, las dos filas de la matriz son múltiplos entre sí. Aunque la salida tiene dos coordenadas, ambas se mueven siempre en la misma dirección. La imagen completa no llena el plano: queda sobre una recta.

Eso significa que el sistema comprime información. Hay cambios en la entrada que no alteran la salida. Antes de calcular una solución, necesitamos describir esa geometría.

**Dirección visual**

Mostrar una nube o retícula en R³ que se proyecta mediante A hacia R². La imagen se contrae a la recta generada por (1,3). No representar la transformación como una reducción física del espacio: indicar que es el mapa lineal definido por la matriz.

**Formulación y datos en pantalla**

A=[[1,−2,−2],[3,−6,−6]]: las dos filas son proporcionales. Retícula {−1,0,1}³ (27 puntos); cada imagen es (s, 3s) con s=x₁−2x₂−2x₃ ∈ [−5, 5]; todas sobre la recta generada por (1,3).

**Qué debe comprenderse**

Que una matriz 2×3 de rango 1 comprime tres dimensiones de entrada en una sola dirección de salida.

**Fidelidad**

La compresión es la acción del mapa lineal, no una reducción física del espacio.

## Escena 2 — Los cuatro subespacios responden preguntas distintas

**Narración**

Antes de nombrarlos, hagamos cuatro preguntas. ¿Qué salidas puede producir la transformación? ¿Qué entradas se pierden porque terminan en cero? ¿Qué direcciones de entrada distingue realmente la transformación? ¿Qué relaciones entre las ecuaciones de salida son redundantes?

Para la matriz del cuaderno, las dos filas son proporcionales y el rango es uno. La imagen de A es la recta generada por el vector uno, tres. El núcleo contiene las entradas que la matriz envía al vector cero; aquí tiene dos dimensiones y puede describirse mediante dos direcciones independientes: los vectores dos, uno, cero y dos, cero, uno. Las direcciones de entrada que sí distingue forman el espacio fila, generado por las filas de la matriz.

Los espacios columna y núcleo izquierdo viven en erre dos; los espacios fila y núcleo viven en erre tres. No son cuatro nombres para lo mismo: cada uno describe qué información llega, qué se pierde y qué relaciones son redundantes.

**Dirección visual**

Dividir la pantalla en dos dominios espaciales que nunca se mezclan: a la izquierda R³ (entrada), a la derecha R² (salida). Presentar las cuatro preguntas una a una, cada una visible desde que la voz la formula. Luego revelar: C(A) en R², N(A) en R³, C(Aᵀ) en R³, N(Aᵀ) en R². Mostrar bases concretas y dimensiones; no colocar un vector de R³ dentro del mismo sistema de ejes de R².

**Formulación y datos en pantalla**

rango 1; C(A)=span{(1,3)} ⊂ R²; N(Aᵀ)=span{(−3,1)} ⊂ R²; C(Aᵀ)=span{(1,−2,−2)} ⊂ R³; N(A)=span{(2,1,0),(2,0,1)} ⊂ R³.

**Qué debe comprenderse**

Que los cuatro subespacios responden preguntas distintas y viven en dominios distintos.

**Fidelidad**

C(A) y N(Aᵀ) viven en R²; C(Aᵀ) y N(A) viven en R³. Ningún vector de R³ se dibuja en los ejes de R².

## Escena 3 — Rango, independencia y bases

**Narración**

Una base es un conjunto de direcciones suficientes para describir todo un subespacio sin redundancia. Si una columna puede construirse como combinación de otras, no añade una dirección nueva.

El rango cuenta cuántas columnas independientes —equivalentemente, cuántas filas independientes— tiene la matriz. El teorema rango-nulidad completa la cuenta: rango más dimensión del núcleo es el número de columnas. Para el núcleo izquierdo, el rango más su dimensión es el número de filas.

La independencia no es una propiedad decorativa. Determina cuánta información nueva aporta cada vector y si las coordenadas de una representación son únicas.

**Dirección visual**

Construir una base a partir de columnas: primero las tres columnas (1,3), (−2,−6) y (−2,−6), todas sobre la misma recta; mostrar que la segunda y la tercera son −2 veces la primera y retirarlas sin cambiar el subespacio generado: queda la base {(1,3)}. Dejar visible la relación rango–nulidad con dimensiones 1+2=3 y 1+1=2 del ejemplo.

**Formulación y datos en pantalla**

Columnas (1,3), (−2,−6), (−2,−6); (−2,−6)=−2·(1,3); base de C(A): {(1,3)}. rango + dim N(A) = 1 + 2 = 3 columnas; rango + dim N(Aᵀ) = 1 + 1 = 2 filas.

**Qué debe comprenderse**

Que el rango cuenta direcciones independientes y que rango más nulidad agota las columnas (y las filas, para el núcleo izquierdo).

**Fidelidad**

Las tres columnas son colineales: hay que retirar dos para llegar a una base; ninguna se «reconstruye con las otras» como si fueran independientes.

## Escena 4 — La ortogonalidad separa lo explicable de lo que queda

**Narración**

Cuando buscamos la parte de un vector que pertenece a un subespacio, la proyección ortogonal elige el punto más cercano. La diferencia entre el vector original y su proyección es el residuo, y ese residuo es perpendicular al subespacio.

Esta propiedad transforma un problema geométrico en una condición algebraica. Si Q contiene columnas ortonormales que forman una base del subespacio, la proyección se calcula como Q por Q transpuesta por el vector. El residuo queda fuera del subespacio, pero en una dirección ortogonal a todo lo que la base puede explicar.

No estamos borrando el residuo. Estamos separando la parte explicada de la parte que el modelo no puede representar.

**Dirección visual**

Mostrar un vector b, su proyección p y el residuo r=b−p. Dibujar un ángulo recto solo después de construir la perpendicularidad. Incluir brevemente `P=QQᵀ` y `Qᵀr=0` cuando la geometría ya esté visible.

**Formulación y datos en pantalla**

Subespacio span{(1,1,1),(1,0,−1)}; Q con columnas (1,1,1)/√3 y (1,0,−1)/√2; b=(2,−1,2); p=QQᵀb=(1,1,1); r=b−p=(1,−2,1); Qᵀr=(0,0).

**Qué debe comprenderse**

Que la proyección elige el punto más cercano del subespacio y deja un residuo ortogonal a todo él.

**Fidelidad**

El ángulo recto se dibuja solo después de construir la perpendicularidad; los mismos b, p y r reaparecen en V016.

## Escena 5 — Construir una base ortogonal

**Narración**

¿Y si los vectores que recibimos no son perpendiculares? El proceso de Gram–Schmidt construye una base ortogonal a partir de ellos. Toma el siguiente vector, le resta sus proyecciones sobre las direcciones ya construidas y conserva solo la parte nueva.

Después normaliza cada vector para que tenga longitud uno. El procedimiento no inventa dimensiones: reorganiza las direcciones del subespacio para que los cálculos sean más claros.

Observa qué ocurre cuando dos vectores de entrada se acercan a estar alineados. La parte que queda después de restar la proyección se vuelve muy pequeña. En aritmética finita, esa resta puede perder precisión y la ortogonalidad calculada puede deteriorarse.

**Dirección visual**

Usar el control de ángulo de la celda interactiva del Cuaderno 03 (explorar_gram_schmidt, θ de 0° a 90°) o el control ε de simulador_ortogonalizacion.html: dos vectores pasan de estar separados a casi paralelos. Mostrar el vector proyectado y el residuo ortogonal; cuando el ángulo tiende a cero, el residuo se contrae. No dibujar un vector residual de longitud cero como si siguiera definiendo una dirección.

**Formulación y datos en pantalla**

v₁=(1,0), v₂=(cos θ, sin θ) (celda explorar_gram_schmidt del Cuaderno 03); u₂=v₂−(q₁·v₂)q₁, ‖u₂‖=sin θ: θ=60° → 0.866; 25° → 0.4226; 5° → 0.0872; 1° → 0.0175.

**Qué debe comprenderse**

Que la parte nueva de v₂ se vuelve diminuta cuando los vectores casi se alinean, y que esa resta pierde precisión en aritmética finita.

**Fidelidad**

No se dibuja un residuo de longitud cero como si definiera una dirección; no se afirma que Gram–Schmidt clásico falle siempre.

## Escena 6 — QR: una base ortonormal y una matriz triangular

**Narración**

La factorización QR expresa una matriz como el producto de Q por R. Las columnas de Q son ortonormales: cada una tiene longitud uno y dos columnas distintas son perpendiculares. R es triangular superior; sus entradas guardan los coeficientes que permiten reconstruir A a partir de esa base.

Gram–Schmidt permite entender cómo se construye Q, pero el procedimiento clásico puede perder ortogonalidad cuando los vectores están casi alineados. El Gram–Schmidt modificado, una segunda pasada de reortogonalización y los reflectores de Householder ofrecen alternativas numéricas con propiedades de estabilidad distintas.

La idea no es memorizar nombres. Es comprender qué aporta la base ortonormal y por qué la forma de calcularla importa cuando los datos están cerca de la dependencia.

**Dirección visual**

Animar A→QR. Primero mostrar columnas de Q como vectores unitarios perpendiculares; mantener visible `QᵀQ=I`. Después revelar R como triangular superior y comprobar visualmente que QR reconstruye A. En un segundo panel, acercar dos columnas de entrada a la dependencia y comparar ‖QᵀQ−I‖₂ para la matriz de Läuchli con ε=10⁻⁸: Gram–Schmidt clásico 0.50; Gram–Schmidt modificado 8.2×10⁻⁹; clásico con segunda pasada de reortogonalización 3.7×10⁻¹⁷; Householder 2.5×10⁻¹⁶ (cifras de doble precisión del script de verificación; el simulador de ortogonalización permite la misma comparación cualitativa con su control ε). No afirmar que Q corrige el condicionamiento de A.

**Formulación y datos en pantalla**

A=QR, QᵀQ=I, R triangular superior. Läuchli [[1,1,1],[ε,0,0],[0,ε,0],[0,0,ε]], ε=10⁻⁸: ‖QᵀQ−I‖₂ = 0.50 (Gram–Schmidt clásico), 8.2×10⁻⁹ (modificado), 3.7×10⁻¹⁷ (clásico con segunda pasada), 2.5×10⁻¹⁶ (Householder).

**Qué debe comprenderse**

Que QR separa una base ortonormal de los coeficientes triangulares y que la ruta de cálculo decide cuánta ortogonalidad se conserva.

**Fidelidad**

Cifras de doble precisión del script de verificación; no se afirma que QR corrija el condicionamiento de A.

## Escena 7 — La conexión con ajustar datos

**Narración**

Ahora podemos anticipar lo que ocurrirá cuando los datos no quepan exactamente en un modelo. El mejor ajuste lineal será una proyección sobre el espacio columna de la matriz de diseño. El residuo será ortogonal a ese espacio.

Por eso las proyecciones y la ortogonalidad no son un tema separado de mínimos cuadrados. Son la geometría que explica por qué el ajuste tiene la propiedad que tiene. En el siguiente bloque veremos cómo esa geometría produce una solución y cómo elegimos una ruta numérica estable para calcularla.

**Dirección visual**

Hacer que el espacio columna se convierta en la familia de rectas o modelos que se ajustarán en V016. La misma idea de proyección debe persistir, pero ahora el vector b representa observaciones y la imagen representa los valores predichos.

**Formulación y datos en pantalla**

min_x ‖Ax−b‖₂; con la matriz de diseño A=[[1,1],[1,0],[1,−1]] y b=(2,−1,2): p=(1,1,1), r=(1,−2,1) (anticipo de V016).

**Qué debe comprenderse**

Que el mejor ajuste lineal será una proyección y su residuo será ortogonal al espacio columna.

**Fidelidad**

No se desarrollan todavía las ecuaciones normales.

## Escena 8 — Preparar la exploración

**Narración**

En los simuladores de subespacios y de ortogonalización, y en las Entregas dos y tres, vas a explorar bases, proyecciones, ortogonalidad y QR. En el Laboratorio dos verás estas proyecciones en un problema de regresión con datos de demanda eléctrica. Antes de mover un control, predice qué debería ocurrir si las columnas se acercan a depender unas de otras.

Después compara la predicción con el residuo, la ortogonalidad y la estabilidad de la base. La pregunta no es solo si una factorización funciona, sino qué información conserva y qué tan confiable es la representación que construimos.

**Dirección visual**

Cierre visual con las cuatro piezas conectadas: subespacio, proyección, residuo y factorización QR. La transición prepara el ajuste de datos sin presentar todavía las ecuaciones normales.

**Formulación y datos en pantalla**

simulador_subespacios.html: u=(1,0,0), v=(α,ε,ε/2). simulador_ortogonalizacion.html: A=[[1,1,1],[1,1+ε,1],[1,1,1+ε]], compara Gram–Schmidt clásico, modificado y Householder.

**Qué debe comprenderse**

Que predecir antes de manipular es parte del método.

**Fidelidad**

La exploración se remite a los simuladores, a las Entregas 2 y 3 y al Laboratorio 2, que aplica proyecciones y QR a la demanda eléctrica horaria.

## Notas de fidelidad y límites

- Matriz de los cuatro subespacios: `A=[[1,-2,-2],[3,-6,-6]]`, rango 1, bases `C(A)=span{(1,3)}`, `C(Aᵀ)=span{(1,-2,-2)}`, `N(A)=span{(2,1,0),(2,0,1)}`, `N(Aᵀ)=span{(-3,1)}`. Las tres columnas son colineales.
- Las dimensiones cumplen rango-nulidad en R³ (1 + 2 = 3) y el teorema equivalente para el núcleo izquierdo en R² (1 + 1 = 2).
- El espacio fila está generado por las filas de A y vive en R³; no se describe como combinación de columnas.
- Gram–Schmidt clásico puede perder ortogonalidad en aritmética finita para vectores casi dependientes; no se afirma que siempre falle. Con la matriz de Läuchli (ε = 10⁻⁸): ‖QᵀQ−I‖₂ = 0.50 (clásico), 8.2×10⁻⁹ (modificado), 3.7×10⁻¹⁷ (clásico con segunda pasada), 2.5×10⁻¹⁶ (Householder). El Cuaderno 03 compara modificado con reortogonalización, Householder y `np.linalg.qr` sobre una matriz 4×2, donde clásico y modificado coinciden; por eso la escena usa la matriz de Läuchli.
- QR se introduce como estructura geométrica y numérica; Householder se presenta como alternativa estable para factorización densa.
- Simuladores del episodio: `simulador_subespacios.html` (Cuaderno 02) y `simulador_ortogonalizacion.html` (Cuaderno 03). `simulador_proyecciones_ajuste.html` pertenece al ajuste de rectas del Cuaderno 05 y no se usa aquí.
- El Laboratorio 2 aplica proyecciones y QR a una regresión armónica de demanda eléctrica; la narración solo lo anuncia en el cierre.

### Duración orientativa

La narración suma 846 palabras: 5,83 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
