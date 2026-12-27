# Conceptos visuales — V012

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 1 — De una curva a una superficie de pequeños aportes

- **Estado inicial:** Región plana R sin partición.
- **Acción:** Una región rectangular se cubre con celdas. Sobre cada celda aparece una pequeña columna de altura f(x,y); los prismas se suman y el volumen aproximado se acerca a una superficie acumulada. La figura mantiene área y altura visualmente diferenciadas.
- **Cámara y composición:** Perspectiva fija (elevación 60°) sobre la región rectangular; las columnas crecen sin mover la cámara.
- **Técnica candidata:** Manim 3D (Prism sobre una malla)
- **Qué debe inferirse:** La integral doble suma contribuciones sobre área, no a lo largo de una línea.
- **Fidelidad:** La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.

### Escena 2 — Refinar la malla y acumular

- **Estado inicial:** Rectángulo R con una superficie suave.
- **Acción:** Una partición 2×2 se refina a 4×4 y 8×8. Los prismas cambian de altura según f=x²+y². Se usa el punto medio de cada celda (como en el Cuaderno 9): 2×2 → 1.125; 4×4 → 1.28125; 8×8 → 1.3203125; exacto 4/3≈1.3333; los rectángulos de la región se mantienen fijos.
- **Cámara y composición:** Perspectiva fija; la malla pasa de 2×2 a 4×4 y 8×8 en el mismo encuadre; un contador numérico acompaña cada refinamiento.
- **Técnica candidata:** Manim 3D (prismas de punto medio y contador)
- **Qué debe inferirse:** Una integral iterada calcula la misma acumulación usando primero una variable y luego la otra.
- **Fidelidad:** Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.

### Escena 3 — Cuando la región no es un rectángulo

- **Estado inicial:** Plano xy sin límites integrales.
- **Acción:** Se construye el triángulo con tres bordes. Una línea vertical se desliza desde x=0 a π/2 y muestra cómo el segmento interior va de y=0 a y=x. Se resaltan por separado el límite exterior y el interior.
- **Cámara y composición:** Vista cenital fija en x∈[0,1.8], y∈[0,1.8]; la línea vertical se desliza de izquierda a derecha.
- **Técnica candidata:** Manim 2D (Polygon y segmento deslizante con ValueTracker)
- **Qué debe inferirse:** Los límites de integración son una descripción geométrica de la región.
- **Fidelidad:** Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos. Ejemplo de área propio del video; el Cuaderno 10 integra x³y+cos x sobre el mismo triángulo.

### Escena 4 — Cambiar el orden sin cambiar la región

- **Estado inicial:** Triángulo D idéntico al final de la escena anterior.
- **Acción:** Se mantiene un contorno fijo del triángulo y se cambia la familia de cortes: primero líneas verticales y luego horizontales. Los límites antiguos se apagan y los nuevos aparecen en la misma región. Una superposición muestra que ambas sumas cubren exactamente el mismo dominio.
- **Cámara y composición:** Vista cenital fija idéntica a la escena 3; solo cambia la familia de cortes.
- **Técnica candidata:** Manim 2D (cortes horizontales y superposición de familias)
- **Qué debe inferirse:** Cambiar el orden significa cambiar la descripción de la región, no cambiar la región.
- **Fidelidad:** Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.

### Escena 5 — En coordenadas polares, el área pequeña no mide lo mismo

- **Estado inicial:** Disco de radio 2 y una celda polar destacada.
- **Acción:** Una celda pequeña en el plano r–θ se transforma en un sector anular. Se amplía la pieza y se muestra el lado radial dr y el arco r dθ. La celda se aproxima por un rectángulo local; aparece el factor r.
- **Cámara y composición:** Dos paneles fijos (plano r–θ a la izquierda, plano xy a la derecha); zoom en la celda transformada.
- **Técnica candidata:** Manim 2D (ApplyFunction de polares a cartesianas y zoom)
- **Qué debe inferirse:** El Jacobiano mide la escala local de área inducida por el cambio de variables.
- **Fidelidad:** Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.

### Escena 6 — En tres dimensiones, la celda se vuelve volumen

- **Estado inicial:** Malla cúbica y función de altura/colores.
- **Acción:** Una caja unidad se discretiza en pequeños voxels; cada voxel contribuye. Después la caja se transforma visualmente en cilindro y esfera con etiquetas de coordenadas, manteniendo la idea de volumen local.
- **Cámara y composición:** Perspectiva 3D con giro lento de 30° alrededor del eje vertical mientras la caja se discretiza.
- **Técnica candidata:** Manim 3D (Cube por voxel y Transform a cilindro y esfera)
- **Qué debe inferirse:** Una integral triple acumula cantidades sobre volumen mediante sumas de pequeños voxels.
- **Fidelidad:** El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.

### Escena 7 — Cilíndricas y esféricas reorganizan el volumen

- **Estado inicial:** Caja, cilindro y esfera del final de la escena anterior.
- **Acción:** Dos pequeños volúmenes diferenciales se construyen físicamente: sector cilíndrico y cuña esférica. Se etiqueta la convención angular φ desde el eje z; una mini brújula indica qué ángulo es polar y cuál azimutal.
- **Cámara y composición:** Perspectiva 3D fija para cada pieza; zoom a la cuña esférica con mini brújula angular en una esquina.
- **Técnica candidata:** Manim 3D (sector cilíndrico y cuña esférica)
- **Qué debe inferirse:** Los Jacobianos reflejan cuánto cambia el elemento de volumen en cada sistema de coordenadas.
- **Fidelidad:** Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.

### Escena 8 — El Jacobiano es la versión local del cambio de escala

- **Estado inicial:** Una pequeña celda de coordenadas y su imagen.
- **Acción:** Una transformación curva se aproxima cerca de un punto por su linealización. Una celda pequeña se convierte en paralelogramo y luego en una caja deformada en 3D. El determinante se resalta como cociente entre áreas o volúmenes locales.
- **Cámara y composición:** Dos paneles fijos: dominio de parámetros y región imagen; zoom a una celda y su paralelogramo.
- **Técnica candidata:** Manim 2D y 3D (linealización local de una transformación)
- **Qué debe inferirse:** El Jacobiano generaliza los factores r y ρ²sinφ.
- **Fidelidad:** T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.

### Escena 9 — Elegir coordenadas también es parte de resolver

- **Estado inicial:** Las tres geometrías aparecen en un tríptico.
- **Acción:** Se muestran tres regiones y tres descripciones: rectángulo, triángulo y disco/esfera. Cada una se conecta a una estrategia adecuada. El episodio termina con una región sin resolver y una pregunta: ¿qué sistema simplifica de verdad sus límites?
- **Cámara y composición:** Tríptico fijo; al final la cámara se acerca a la región sin resolver.
- **Técnica candidata:** Manim 2D (tríptico y pregunta final)
- **Qué debe inferirse:** El estudiante debe justificar la representación antes de evaluar la integral.
- **Fidelidad:** No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.
## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
