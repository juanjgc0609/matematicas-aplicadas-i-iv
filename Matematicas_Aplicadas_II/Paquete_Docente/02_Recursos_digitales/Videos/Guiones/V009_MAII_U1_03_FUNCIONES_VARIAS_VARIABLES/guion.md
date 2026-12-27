# V009 — Leer una superficie: funciones de varias variables y curvas de nivel

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U1  
**ID curricular:** `VID-MAII-U1-03`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 04 — Funciones de varias variables: dominio, geometría, límites y continuidad  
**Laboratorio:** Laboratorio 2 — Ajuste de caudal y temperatura de un proceso (lectura del mapa de niveles de costo)  
**Entregas:** Entrega 3 — Funciones de varias variables y geometría de nivel  
**Simuladores:** `simulador_funciones_varias_variables.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 678 palabras; 4,68 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo reconstruimos el comportamiento de un sistema cuando su salida depende de más de una entrada, y qué puede ocultar una gráfica?

## Propósito didáctico

Interpretar funciones escalares y vectoriales de varias variables a través de dominios, superficies, curvas de nivel, campos y límites dependientes de la trayectoria.

## Escena 1 — Una salida depende de dos controles

**Intención narrativa**

Motivar la función multivariable con un mapa de entrada y respuesta.

**Narración**

Un sistema puede responder a dos variables al mismo tiempo. Una placa, por ejemplo, puede tener una temperatura que depende de la posición horizontal y vertical. Si solo cambiamos una coordenada, vemos una sección; pero la respuesta completa vive sobre todo el plano. En vez de una curva, necesitamos una superficie. La pregunta es cómo leerla sin perdernos en tres dimensiones.

**Dirección visual**

Aparece un plano de coordenadas x,y. Un punto se desplaza sobre el plano y una altura z crece sobre él. La superficie se construye como una sábana de alturas, no como un objeto sólido físico. Se marca que cada par (x,y) tiene una salida escalar z.

**Formulación y datos en pantalla**

z=f(x,y), f:D⊂R²→R.

**Qué debe comprenderse**

Una función de dos variables asigna una salida a cada par de entradas permitido.

**Fidelidad**

Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.

## Escena 2 — El dominio es el mapa donde la función existe

**Intención narrativa**

Hacer que el dominio sea parte central antes de mostrar toda la superficie.

**Narración**

Antes de dibujar la superficie, debemos saber dónde está definida. No todo par de entradas produce una salida real. Si la fórmula contiene una raíz cuadrada, el radicando no puede ser negativo. Si contiene un logaritmo, su argumento debe ser positivo. Esas condiciones recortan el mapa de entradas. También debemos saber si el borde pertenece al dominio: en la semiesfera lo incluimos porque la raíz puede valer cero; en el logaritmo excluimos la recta donde el argumento se anula. Una superficie sin su dominio puede sugerir que el modelo existe donde en realidad no está definido.

**Dirección visual**

Dos modelos aparecen como mapas de dominio: log(x−y) ocupa solo el semiplano x>y; la semiesfera superior sqrt(4−x²−y²) ocupa el disco x²+y²≤4. El borde x²+y²=4 se dibuja con línea continua porque pertenece al dominio; la recta x=y se dibuja discontinua porque queda excluida.

**Formulación y datos en pantalla**

log(x−y): x>y. f(x,y)=sqrt(4−x²−y²): x²+y²≤4.

**Qué debe comprenderse**

El dominio restringe qué entradas tienen significado matemático.

**Fidelidad**

El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.

## Escena 3 — La superficie es una respuesta para cada punto

**Intención narrativa**

Mostrar la relación entre dominio y gráfico.

**Narración**

Ahora elevemos cada punto del dominio hasta la altura que indica la función. Para la semiesfera, el centro del disco alcanza altura dos y el borde llega a cero. La figura completa no es una esfera: es solo la mitad superior. Si cambiamos la función, cambia la geometría de la superficie, pero el dominio sigue siendo el mapa de entradas que autorizó la construcción.

**Dirección visual**

La semiesfera se construye desde el disco de radio dos; la altura se dibuja punto por punto. El borde se mantiene sobre z=0 y el centro alcanza z=2. Cámara en perspectiva moderada y después vista superior.

**Formulación y datos en pantalla**

z=sqrt(4−x²−y²), máximo z=2 en (0,0); z=0 cuando x²+y²=4.

**Qué debe comprenderse**

La superficie codifica una salida por cada punto del dominio.

**Fidelidad**

No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.

## Escena 4 — Una curva de nivel corta la superficie a una misma altura

**Intención narrativa**

Explicar curvas de nivel y lectura de contornos.

**Narración**

A veces la perspectiva tridimensional oculta más de lo que revela. Podemos fijar una altura ce y preguntar qué entradas producen exactamente esa salida. La intersección entre la superficie y el plano horizontal de altura ce se proyecta sobre el plano de las entradas como una curva de nivel. Es una manera de mirar la misma función desde arriba. En la semiesfera, las curvas de nivel son circunferencias concéntricas, que en la cima se reducen a un punto: al acercarnos al borde, la altura disminuye.

**Dirección visual**

Planos horizontales z=c atraviesan la semiesfera. Cada intersección se proyecta al piso como un círculo. Los contornos aparecen en una vista superior con rótulos c; al regresar a 3D se muestra que todos describen la misma superficie.

**Formulación y datos en pantalla**

f(x,y)=c ⇒ x²+y²=4−c², 0≤c≤2. Para c=2 el nivel es solo (0,0).

**Qué debe comprenderse**

Las curvas de nivel permiten leer una función multivariable sin depender de la perspectiva.

**Fidelidad**

Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.

## Escena 5 — Una función no tiene por qué ser una altura

**Intención narrativa**

Distinguir campos escalares y vectoriales.

**Narración**

Hasta ahora cada punto recibía un número: una temperatura, una presión o una intensidad. Pero también podemos asignar una flecha a cada punto: una dirección y una magnitud. Eso es un campo vectorial. Si una corriente gira alrededor de un centro, las flechas pueden ser tangentes a círculos. La superficie y el campo responden preguntas diferentes: cuánto vale algo y hacia dónde apunta una acción local.

**Dirección visual**

La superficie escalar se desvanece y aparece una retícula de flechas del campo F(x,y)=(-y,x). Las flechas se muestran tangentes a círculos centrados en el origen. Una partícula sigue una circunferencia sin aumentar su radio.

**Formulación y datos en pantalla**

F(x,y)=(-y,x); F·(x,y)=0.

**Qué debe comprenderse**

Escalar y vectorial son tipos distintos de función multivariable.

**Fidelidad**

Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.

## Escena 6 — ¿Existe un límite en el punto?

**Intención narrativa**

Introducir la dependencia de trayectoria con una contradicción visible.

**Narración**

En una variable nos acercamos a un punto desde la izquierda o desde la derecha. En dos variables hay infinitas maneras de aproximarnos: rectas, parábolas, espirales y curvas. Para que exista un límite, todas deben conducir al mismo valor. Probemos con una función que parece sencilla. Si nos acercamos por el eje equis, el resultado tiende a cero. Si lo hacemos por la diagonal donde ye es igual a equis, el valor tiende a un medio. Dos caminos bastan para demostrar que el límite no existe.

**Dirección visual**

Una cámara cenital muestra curvas que llegan al origen. Sobre el camino y=0, la altura permanece en cero; sobre y=x, permanece en 1/2. Los valores de llegada quedan simultáneamente en pantalla y el origen se marca como punto de prueba.

**Formulación y datos en pantalla**

f(x,y)=xy/(x²+y²), (x,y)≠(0,0). Por y=0: 0. Por y=x: 1/2.

**Qué debe comprenderse**

En varias variables, la aproximación depende de la trayectoria y todas deben coincidir para que exista el límite.

**Fidelidad**

Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.

## Escena 7 — Muchos caminos no prueban que el límite exista

**Intención narrativa**

Evitar la falacia de probar unas cuantas trayectorias.

**Narración**

Pero cuidado: si probamos diez caminos y todos dan cero, todavía no hemos demostrado que el límite exista. Puede haber una trayectoria que no hayamos probado. Mira esta función: sobre los dos ejes vale cero, y también tiende a cero por cualquier recta que pase por el origen. Sin embargo, sobre la parábola ye igual a equis al cuadrado se acerca a un medio. Los caminos sirven para descubrir una contradicción, no para certificar por sí solos que todas las aproximaciones coinciden.

**Dirección visual**

Se prueban primero los ejes y ambos dejan una estela en cero. Después aparece una curva parabólica que se desliza hacia el origen y mantiene altura 1/2. La cámara abre el plano completo y muestra que las trayectorias probadas eran solo unas pocas.

**Formulación y datos en pantalla**

g(x,y)=x²y/(x⁴+y²). Ejes: 0. Por toda recta y=mx: 0. Por y=x²: 1/2.

**Qué debe comprenderse**

Comprobar caminos puede refutar un límite, pero no suele bastar para demostrar su existencia.

**Fidelidad**

La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.

## Escena 8 — La geometría también depende de cómo miramos

**Intención narrativa**

Integrar superficie, cortes y contornos como vistas complementarias.

**Narración**

Una superficie, sus curvas de nivel y sus cortes no son tres objetos distintos: son tres formas de interrogar la misma función. La perspectiva muestra alturas; los contornos muestran dónde la salida es igual; los cortes muestran qué ocurre cuando fijamos una entrada. Elegir una representación adecuada es parte del análisis, no un adorno de la gráfica.

**Dirección visual**

Un único modelo sencillo se muestra en tres vistas sincronizadas: superficie 3D, mapa de curvas de nivel y dos cortes coordenados. Al mover un punto, las tres vistas resaltan la misma entrada y salida.

**Formulación y datos en pantalla**

z=f(x,y); cortes f(x,y₀), f(x₀,y); niveles f(x,y)=c.

**Qué debe comprenderse**

La representación correcta revela distintos aspectos del mismo modelo.

**Fidelidad**

Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.

## Escena 9 — Antes de calcular, aprende a leer el mapa

**Intención narrativa**

Preparar Laboratorio 2 y V010.

**Narración**

En el simulador de funciones de varias variables elegirás una superficie, moverás sus cortes y observarás sus curvas de nivel; en el Laboratorio dos leerás un mapa de niveles de costo. Antes de buscar una pendiente o un máximo, identifica primero dónde existe el modelo, qué representa cada eje y qué curva corresponde a cada nivel. En el siguiente video añadiremos una pregunta nueva: si cambiamos un poco las entradas, ¿cuánto cambia la salida y en qué dirección crece más rápido?

**Dirección visual**

El simulador de funciones de varias variables aparece como tablero inicial sin ejecutar un recorrido. Se marca dominio, punto y nivel seleccionado; queda preparada una transición a un plano tangente que no se muestra aún.

**Formulación y datos en pantalla**

Preparación: dominio, superficie, curvas de nivel y punto de evaluación.

**Qué debe comprenderse**

V009 deja al estudiante preparado para estudiar cambio local en V010.

**Fidelidad**

No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
