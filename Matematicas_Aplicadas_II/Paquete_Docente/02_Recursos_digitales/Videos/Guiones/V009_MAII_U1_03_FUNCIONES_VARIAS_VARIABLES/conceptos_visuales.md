# Conceptos visuales — V009

## Principio de diseño

La visualización debe demostrar una relación matemática, no decorar una explicación ya completa. Manim es la herramienta preferente para superficies, puntos, vectores, curvas, transformaciones, campos y regiones. Blender o composición híbrida se consideran únicamente si el fenómeno físico o espacial gana comprensión real; no se presupone su uso.

## Secuencias visuales distintivas

### Escena 1 — Una salida depende de dos controles

- **Estado inicial:** Solo se ve el plano xy y dos deslizadores x,y.
- **Acción:** Aparece un plano de coordenadas x,y. Un punto se desplaza sobre el plano y una altura z crece sobre él. La superficie se construye como una sábana de alturas, no como un objeto sólido físico. Se marca que cada par (x,y) tiene una salida escalar z.
- **Cámara y composición:** Vista en perspectiva moderada (elevación 60°, azimut −45°) del plano xy; cámara fija mientras el punto se desplaza y la altura crece.
- **Técnica candidata:** Manim 3D (ThreeDScene con Surface)
- **Qué debe inferirse:** Una función de dos variables asigna una salida a cada par de entradas permitido.
- **Fidelidad:** Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.

### Escena 2 — El dominio es el mapa donde la función existe

- **Estado inicial:** Plano xy con puntos candidatos.
- **Acción:** Dos modelos aparecen como mapas de dominio: log(x−y) ocupa solo el semiplano x>y; la semiesfera superior sqrt(4−x²−y²) ocupa el disco x²+y²≤4. El borde x²+y²=4 se dibuja con línea continua porque pertenece al dominio; la recta x=y se dibuja discontinua porque queda excluida.
- **Cámara y composición:** Vista cenital fija; dos mapas de dominio en paneles paralelos con la misma escala x∈[−3,3], y∈[−3,3].
- **Técnica candidata:** Manim 2D (regiones sombreadas con borde continuo o discontinuo)
- **Qué debe inferirse:** El dominio restringe qué entradas tienen significado matemático.
- **Fidelidad:** El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.

### Escena 3 — La superficie es una respuesta para cada punto

- **Estado inicial:** El disco de dominio de la escena anterior.
- **Acción:** La semiesfera se construye desde el disco de radio dos; la altura se dibuja punto por punto. El borde se mantiene sobre z=0 y el centro alcanza z=2. Cámara en perspectiva moderada y después vista superior.
- **Cámara y composición:** Perspectiva moderada (elevación 65°) mientras la superficie crece; al final transición a vista superior.
- **Técnica candidata:** Manim 3D (Surface construida radialmente)
- **Qué debe inferirse:** La superficie codifica una salida por cada punto del dominio.
- **Fidelidad:** No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.

### Escena 4 — Una curva de nivel corta la superficie a una misma altura

- **Estado inicial:** La semiesfera completa permanece fija.
- **Acción:** Planos horizontales z=c atraviesan la semiesfera. Cada intersección se proyecta al piso como un círculo. Los contornos aparecen en una vista superior con rótulos c; al regresar a 3D se muestra que todos describen la misma superficie.
- **Cámara y composición:** Perspectiva fija mientras los planos z=c descienden; giro a vista cenital para el mapa de contornos y regreso a perspectiva.
- **Técnica candidata:** Manim 3D (planos de corte y ParametricFunction proyectada)
- **Qué debe inferirse:** Las curvas de nivel permiten leer una función multivariable sin depender de la perspectiva.
- **Fidelidad:** Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.

### Escena 5 — Una función no tiene por qué ser una altura

- **Estado inicial:** Plano de curvas de nivel y flechas apagadas.
- **Acción:** La superficie escalar se desvanece y aparece una retícula de flechas del campo F(x,y)=(-y,x). Las flechas se muestran tangentes a círculos centrados en el origen. Una partícula sigue una circunferencia sin aumentar su radio.
- **Cámara y composición:** Vista cenital fija en x∈[−3,3], y∈[−3,3]; la partícula recorre una circunferencia sin mover la cámara.
- **Técnica candidata:** Manim 2D (ArrowVectorField y partícula con trayectoria)
- **Qué debe inferirse:** Escalar y vectorial son tipos distintos de función multivariable.
- **Fidelidad:** Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.

### Escena 6 — ¿Existe un límite en el punto?

- **Estado inicial:** Superficie de la función alrededor del origen.
- **Acción:** Una cámara cenital muestra curvas que llegan al origen. Sobre el camino y=0, la altura permanece en cero; sobre y=x, permanece en 1/2. Los valores de llegada quedan simultáneamente en pantalla y el origen se marca como punto de prueba.
- **Cámara y composición:** Vista cenital fija con zoom al disco de radio 1 alrededor del origen; después inclinación breve a perspectiva para ver las alturas 0 y 1/2.
- **Técnica candidata:** Manim 3D (Surface y trayectorias con ValueTracker)
- **Qué debe inferirse:** En varias variables, la aproximación depende de la trayectoria y todas deben coincidir para que exista el límite.
- **Fidelidad:** Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.

### Escena 7 — Muchos caminos no prueban que el límite exista

- **Estado inicial:** Plano xy con dos ejes trazados.
- **Acción:** Se prueban primero los ejes y ambos dejan una estela en cero. Después aparece una curva parabólica que se desliza hacia el origen y mantiene altura 1/2. La cámara abre el plano completo y muestra que las trayectorias probadas eran solo unas pocas.
- **Cámara y composición:** Vista cenital fija; los ejes y varias rectas dejan estelas en cero; al final la cámara se abre a todo el plano.
- **Técnica candidata:** Manim 2D con valores animados (ValueTracker sobre trayectorias)
- **Qué debe inferirse:** Comprobar caminos puede refutar un límite, pero no suele bastar para demostrar su existencia.
- **Fidelidad:** La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.

### Escena 8 — La geometría también depende de cómo miramos

- **Estado inicial:** Tres paneles apagados y una sola función común.
- **Acción:** Un único modelo sencillo se muestra en tres vistas sincronizadas: superficie 3D, mapa de curvas de nivel y dos cortes coordenados. Al mover un punto, las tres vistas resaltan la misma entrada y salida.
- **Cámara y composición:** Tres paneles fijos sincronizados; un punto común se mueve y se resalta a la vez en los tres.
- **Técnica candidata:** Manim 3D y 2D combinados en paneles sincronizados
- **Qué debe inferirse:** La representación correcta revela distintos aspectos del mismo modelo.
- **Fidelidad:** Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.

### Escena 9 — Antes de calcular, aprende a leer el mapa

- **Estado inicial:** La superficie y sus contornos permanecen visibles.
- **Acción:** El simulador de funciones de varias variables aparece como tablero inicial sin ejecutar un recorrido. Se marca dominio, punto y nivel seleccionado; queda preparada una transición a un plano tangente que no se muestra aún.
- **Cámara y composición:** Plano fijo del tablero del simulador; acercamiento final al punto seleccionado.
- **Técnica candidata:** Captura recreada del simulador en Manim (sin ejecutar recorridos)
- **Qué debe inferirse:** V009 deja al estudiante preparado para estudiar cambio local en V010.
- **Fidelidad:** No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.
## Restricciones globales

- Mantener ejes, unidades, escalas y dominio consistentes entre comparaciones.
- No deformar visualmente objetos ni usar perspectiva para esconder singularidades o errores.
- Las fórmulas se muestran cuando la voz ha creado la necesidad de ellas.
- Los ejemplos probabilísticos deben diferenciar aleatoriedad, esperanza y una realización concreta.
- Los segundos, cámaras y transiciones del storyboard son provisionales (145 palabras/min) hasta aprobar la voz y disponer de marcas de tiempo por palabra; no fijar FPS ni encuadres finales antes de esa aprobación.
