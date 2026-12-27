# V013 — Integrar sin recorrer cada celda: Monte Carlo y cuasi-Monte Carlo

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U3  
**ID curricular:** `VID-MAII-U3-02`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 12 — Monte Carlo y cuasi-Monte Carlo para integración múltiple  
**Laboratorio:** Laboratorio 3 — Masa de un lote cilíndrico con densidad variable  
**Entregas:** Entrega 7 — Integrales triples y métodos Monte Carlo  
**Simuladores:** `simulador_monte_carlo.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 700 palabras; 4,83 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo estimamos una integral cuando una malla regular se vuelve demasiado costosa, y qué evidencia necesitamos para confiar en el promedio?

## Propósito didáctico

Interpretar la integral como esperanza, construir estimadores Monte Carlo, cuantificar variabilidad, comprender la escala N⁻¹ᐟ² y comparar con cuasi-Monte Carlo/Sobol bajo presupuestos equivalentes.

## Escena 1 — Una malla que explota al aumentar la dimensión

**Intención narrativa**

Motivar Monte Carlo por costo de discretización y dimensión.

**Narración**

Para integrar una función sobre un cuadrado, una malla de cien divisiones por lado necesita diez mil celdas. En seis dimensiones, cien divisiones por coordenada exigirían un millón de millones de celdas. La idea de sumar pequeñas cajas sigue siendo válida, pero el costo crece demasiado rápido. ¿Podemos estimar la misma cantidad sin visitar todas las celdas?

**Dirección visual**

Una malla 2D se refina; el conteo de celdas crece cuadráticamente. El cuadrado se transforma en una secuencia de cubos y luego en un hipercubo simbólico con contador N^d; no se intenta dibujar literalmente seis dimensiones. Pausa de predicción de ~2 s tras «¿Podemos estimar la misma cantidad sin visitar todas las celdas?».

**Formulación y datos en pantalla**

N^d celdas con N divisiones por coordenada y dimensión d.

**Qué debe comprenderse**

El crecimiento de costo con dimensión motiva métodos basados en muestreo.

**Fidelidad**

Ejemplo de costo combinatorio de una cuadratura tensorial uniforme; otras cuadraturas pueden explotar estructura y no comparten exactamente ese costo.

## Escena 2 — Una integral puede convertirse en una esperanza

**Intención narrativa**

Derivar estimador Monte Carlo a partir de una variable uniforme.

**Narración**

Si el dominio es el cubo unidad y elegimos un punto al azar con distribución uniforme, el valor esperado de la función en ese punto coincide con su integral. La integral se convierte en una esperanza. Y una esperanza puede estimarse mediante un promedio de muestras. Ya no intentamos visitar todos los puntos de una rejilla: observamos una colección de puntos y promediamos lo que la función vale en ellos.

**Dirección visual**

Puntos uniformes aparecen sobre el cuadrado unidad. En cada punto se eleva una barra con altura f(u). Las alturas se reúnen en una suma y luego en un promedio. El dominio se extiende simbólicamente a d dimensiones sin fingir una visualización literal.

**Formulación y datos en pantalla**

I=∫_[0,1]^d f(u)du=E[f(U)], U~Unif([0,1]^d); Î_N=(1/N)Σᵢ f(Uᵢ).

**Qué debe comprenderse**

Monte Carlo reemplaza una suma exhaustiva por un promedio de evaluaciones aleatorias.

**Fidelidad**

La equivalencia se muestra para el cubo unidad y muestreo uniforme. Para otros dominios/distribuciones aparece una transformación o ponderación.

## Escena 3 — El promedio tiene variabilidad

**Intención narrativa**

Explicar error estándar, tasa N⁻¹/² y no monotonía.

**Narración**

Dos corridas con el mismo número de muestras pueden producir promedios distintos. Si las evaluaciones tienen varianza finita y las muestras son independientes, el error estándar del promedio se estima con la desviación estándar muestral dividida por la raíz de ene. Por eso el error típico es proporcional a uno sobre la raíz de ene. Si queremos reducirlo a la mitad, necesitamos aproximadamente cuadruplicar las muestras. El error estándar estima la variabilidad del estimador bajo el modelo de muestreo; no es automáticamente el error absoluto que observamos frente al valor exacto. Y hay un detalle esencial: una nueva muestra puede empeorar temporalmente la estimación. La convergencia no es una promesa de mejora en cada paso.

**Dirección visual**

Se ejecutan varias corridas independientes con N creciente. El promedio oscila alrededor de una línea de referencia; una banda típica se estrecha gradualmente sin descenso monótono. Se compara N, 4N y 100N.

**Formulación y datos en pantalla**

SE(Î_N)≈s/√N; escala típica O(N⁻¹/²).

**Qué debe comprenderse**

Aumentar muestras reduce la escala típica del error, no garantiza mejora monótona de cada corrida.

**Fidelidad**

La aproximación del error estándar requiere varianza finita y condiciones de muestreo apropiadas. No confundir error estándar con error absoluto verdadero.

## Escena 4 — Un experimento bidimensional que podemos comprobar

**Intención narrativa**

Presentar un ejemplo con integral exacta, MC y SE.

**Narración**

Tomemos la función exponencial de equis más ye sobre el cuadrado unidad. Esta integral se puede calcular exactamente: el cuadrado de la diferencia entre el número e y uno, aproximadamente dos coma noventa y cinco. En una corrida reproducible con cien mil muestras pseudoaleatorias, el promedio es aproximadamente dos coma novecientos cuarenta y cuatro, con un error estándar estimado de unas cuatro milésimas. El valor exacto permite evaluar esta corrida; el algoritmo Monte Carlo no lo conoce de antemano.

**Dirección visual**

La superficie e^(x+y) se muestra sobre el cuadrado. Aparecen los puntos y sus alturas; luego se juntan en un promedio. Una regla horizontal indica el valor exacto y otra marca la estimación de la corrida.

**Formulación y datos en pantalla**

I=(e−1)²≈2.95249244. Semilla 2026, N=100000: MC≈2.94436504; SE≈0.00386189.

**Qué debe comprenderse**

El estimador produce un resultado y el error estándar ofrece una medida de variabilidad muestral.

**Fidelidad**

Una sola corrida reproducible; el error absoluto observado es ≈0.0081274. No usar el valor exacto como si fuese parte del algoritmo. El error observado equivale a unas 2,1 veces el SE: plausible para una sola corrida.

## Escena 5 — Al transformar el dominio, vuelve el Jacobiano

**Intención narrativa**

Conectar Monte Carlo y cambio de variables de V012.

**Narración**

Si el dominio no es el cubo unidad, podemos transformar puntos desde un dominio sencillo hacia la región que queremos. Pero una transformación puede estirar unas zonas y comprimir otras. Para conservar la integral original debemos ponderar cada muestra por el valor absoluto del determinante jacobiano. La misma geometría que apareció en el cambio de variables también aparece al diseñar un muestreo correcto.

**Dirección visual**

Se transforma una nube uniforme desde el cuadrado a una región curvada. La densidad visual de puntos cambia; después cada punto recibe como peso el valor absoluto del determinante jacobiano en su preimagen; con f=1, el promedio ponderado recupera el área de la región curvada.

**Formulación y datos en pantalla**

∫_D f(x)dx=∫_[0,1]^d f(T(u))|det DT(u)|du, para una parametrización adecuada.

**Qué debe comprenderse**

El cambio de variables mantiene la integral si incorpora el Jacobiano.

**Fidelidad**

La transformación debe cubrir el dominio con las hipótesis necesarias; no basta con deformar puntos sin corregir escala.

## Escena 6 — Cuasi-Monte Carlo organiza los puntos

**Intención narrativa**

Presentar baja discrepancia y secuencias Sobol con comparación justa.

**Narración**

El muestreo pseudoaleatorio puede dejar huecos y formar agrupaciones. Cuasi-Monte Carlo utiliza puntos de baja discrepancia, diseñados para cubrir el dominio de manera más uniforme. Las secuencias de Sobol son un ejemplo. No son simplemente números aleatorios más rápidos: su distribución está estructurada. En problemas suficientemente regulares pueden mejorar la precisión para el mismo número de evaluaciones, aunque no existe una mejora universal para toda función o dimensión.

**Dirección visual**

Dos paneles muestran el mismo número de puntos sobre el mismo cuadrado: una nube pseudoaleatoria y una secuencia Sobol. Se comparan huecos y agrupaciones con la misma escala, sin acelerar una nube ni ocultar puntos.

**Formulación y datos en pantalla**

Puntos pseudoaleatorios frente a secuencia de baja discrepancia; igual N, dominio e integrando.

**Qué debe comprenderse**

Cuasi-Monte Carlo diseña cobertura; no convierte toda integral en un problema con error garantizado menor.

**Fidelidad**

Sobol no debe llamarse simplemente “más uniforme en todo caso”; la ventaja depende de regularidad, dimensión, transformación y función.

## Escena 7 — Una comparación reproducible en seis dimensiones

**Intención narrativa**

Mostrar el resultado del Cuaderno 12 con cautela estadística.

**Narración**

En seis dimensiones, integremos la exponencial de menos la suma de las seis coordenadas sobre el cubo unidad, con el mismo integrando y las mismas sesenta y cinco mil quinientas treinta y seis evaluaciones para los dos métodos. El valor exacto es aproximadamente cero coma cero seis cuatro. En esta corrida, Monte Carlo se aleja del valor exacto en unas cinco diezmilésimas; la corrida Sobol aleatorizada, en apenas unas dos diezmillonésimas. La segunda quedó mucho más cerca en este experimento. Pero una realización no demuestra una superioridad universal. Para estudiar la variabilidad de Sobol aleatorizado necesitamos varias réplicas independientes.

**Dirección visual**

Dos estimaciones aparecen sobre una recta numérica con el exacto. Se mantienen constantes integrando, dimensión, dominio y N. El resultado Sobol está muy cerca; un rótulo explícito dice “una realización reproducible, no una garantía general”.

**Formulación y datos en pantalla**

f(u)=exp(−(u₁+…+u₆)); I=(1−e⁻¹)^6≈0.063796887676. Semilla 2026, N=65536: MC≈0.064272643892; SE≈0.000195741530; Sobol scrambled≈0.063797103868. Reproducir con default_rng(2026).random((65536,6)) y qmc.Sobol(d=6, scramble=True, seed=2026).random_base2(16).

**Qué debe comprenderse**

Comparación justa exige mismo problema y presupuesto; inferencia requiere réplicas o análisis adecuado.

**Fidelidad**

No tratar el SE de MC como intervalo formal del resultado Sobol. Una sola corrida Sobol no proporciona por sí sola una estimación convencional de incertidumbre.

## Escena 8 — Una densidad conjunta también se integra

**Intención narrativa**

Conectar integración múltiple, marginales y esperanza.

**Narración**

Una integral múltiple también puede representar probabilidad. Sobre el cuadrado unidad, la función que vale equis más ye es una densidad conjunta válida: es no negativa y su integral total vale uno. Si integramos respecto de ye obtenemos la marginal de equis; si integramos respecto de equis, la de ye. Y al ponderar por la variable correspondiente obtenemos su esperanza. La integral conecta geometría con probabilidades y promedios.

**Dirección visual**

Una superficie de densidad aparece sobre el cuadrado unidad. Se integra en una dirección y la proyección forma una marginal; se repite en la otra. Finalmente se representa el centro de masa probabilístico como esperanza.

**Formulación y datos en pantalla**

p(x,y)=x+y, 0≤x,y≤1; p_X(x)=x+1/2; p_Y(y)=y+1/2; E[X]=E[Y]=7/12.

**Qué debe comprenderse**

Las integrales múltiples pueden producir probabilidades y esperanzas.

**Fidelidad**

La densidad integra uno. No confundir este ejemplo probabilístico con la matriz de covarianza del Cuaderno 3.

## Escena 9 — Elegir entre cuadratura, Monte Carlo y cuasi-Monte Carlo

**Intención narrativa**

Cerrar con criterios de selección en lugar de ranking.

**Narración**

Monte Carlo no es la respuesta automática a toda integral de alta dimensión. Si hay pocas variables, una función suave y límites sencillos, la cuadratura adaptativa puede ser más eficiente. Si la dimensión crece o la geometría dificulta una malla, Monte Carlo y cuasi-Monte Carlo pueden ser alternativas. La elección depende de la dimensión, regularidad, dominio, varianza, presupuesto y tolerancia. En el Laboratorio tres tendrás que explicar no solo qué número obtuviste, sino por qué el método elegido ofrece evidencia suficiente.

**Dirección visual**

Se muestran tres problemas y una decisión razonada: baja dimensión y función suave → cuadratura; dimensión mayor y varianza finita → MC; integrando regular con estructura favorable → evaluar QMC. No hay podio de métodos.

**Formulación y datos en pantalla**

Comparar costo, regularidad, dimensión, error y presupuesto de evaluaciones.

**Qué debe comprenderse**

El mejor método depende de la estructura y de la evidencia que el problema requiere.

**Fidelidad**

No dar una regla universal por dimensión sin considerar integrando y dominio.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
