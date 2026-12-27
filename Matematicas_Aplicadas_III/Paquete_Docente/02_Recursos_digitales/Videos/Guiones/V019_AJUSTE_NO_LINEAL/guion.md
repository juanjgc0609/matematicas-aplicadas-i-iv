# V019 — Una curva puede ajustarse y aun así no contar toda la historia

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U3  
**ID curricular:** `VID-MAIII-U3-02`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 10 (mínimos cuadrados no lineales, Gauss–Newton y Levenberg–Marquardt)  
**Laboratorio:** Laboratorio 3 — Problemas inversos, regularización y PCA (deconvolución regularizada y monitoreo con PCA; el ajuste no lineal del video se practica en la Entrega 6)  
**Entregas:** Entrega 6 — Problemas inversos, regularización y ajuste no lineal  
**Simuladores:** `simulador_gauss_newton.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 922 palabras; 6,36 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede un modelo seguir de cerca cinco observaciones y, aun así, determinar unos parámetros mejor que otros? El episodio sigue un ajuste exponencial desde un paso numérico que se excede hasta el diagnóstico de qué información contienen realmente los datos.

## Propósito didáctico

Que el estudiante formule un ajuste no lineal como minimización de residuos, entienda Gauss–Newton como linealización local con el Jacobiano y Levenberg–Marquardt como amortiguamiento del paso, y distinga un buen ajuste de una identificación precisa de los parámetros mediante la descomposición en valores singulares del Jacobiano, los residuos y los límites de la extrapolación.

## Escena 1 — Cinco observaciones, tres parámetros

**Narración**

En mínimos cuadrados lineales ya vimos una geometría: el vector observado se proyecta sobre el espacio de modelos y el residuo queda perpendicular. Ahora la pregunta cambia. ¿Qué hacemos cuando los parámetros ya no aparecen linealmente en el modelo?

El Cuaderno diez comienza con cinco observaciones de una respuesta que decae. Queremos describirlas con una amplitud, una tasa y un nivel de fondo. Es el Experimento A: cinco observaciones, que usaremos para estudiar ajuste e identificabilidad.

Una curva puede pasar muy cerca de los puntos y, aun así, dejar dudas sobre cuánto conocemos cada parámetro. ¿Cómo distinguimos un buen ajuste de una identificación precisa?

**Dirección visual**

Mostrar rótulo persistente «Experimento A · 5 observaciones» junto a t=[0,1,2,3,4] y y=[5.0,3.1,2.0,1.3,0.9]. No mostrar el experimento de 35 puntos todavía. La primera transición conecta con V016: el problema lineal se proyectaba sobre un espacio fijo; aquí el espacio tangente/Jacobiano depende del parámetro actual.

**Formulación y datos en pantalla**

Experimento A: t=[0,1,2,3,4], y=[5.0,3.1,2.0,1.3,0.9]; modelo h(t)=a·e^(−kt)+c con amplitud a, tasa k y fondo c.

**Qué debe comprenderse**

Que un buen ajuste visual no garantiza conocer cada parámetro con la misma precisión.

**Fidelidad**

Sin unidades físicas; el Experimento A es el del Cuaderno 10.

## Escena 2 — El modelo y sus parámetros

**Narración**

El cuaderno utiliza un modelo de decaimiento con nivel de fondo: una amplitud inicial multiplicada por una exponencial, más una constante. La amplitud controla cuánto puede caer la respuesta; la tasa de decaimiento controla la rapidez; y el nivel de fondo fija la asíntota a la que se aproxima.

La dificultad es que los parámetros aparecen dentro de la exponencial y no de forma lineal. No basta con resolver una ecuación lineal para cada uno. Debemos buscar una combinación de parámetros que haga pequeños los residuos: las diferencias entre lo que predice el modelo y lo que observamos.

La función objetivo suma los cuadrados de esos residuos. El factor de un medio se introduce por comodidad al derivar; no cambia el punto que minimiza el ajuste.

**Dirección visual**

Construir la curva desde tres controles conceptuales: amplitud, tasa y fondo. Mostrar que cambiar `a`, `k` o `c` altera partes diferentes de la curva. Después marcar cada observación con un segmento vertical hasta la curva: esos segmentos son los residuos. Introducir la función objetivo solo después de que el espectador vea las distancias que se quieren reducir.

**Formulación y datos en pantalla**

h(t;a,k,c)=a·e^(−kt)+c; r_i(θ)=h(t_i;θ)−y_i; φ(θ)=½‖r(θ)‖². Deslizadores centrados en θ*≈(4.70, 0.512, 0.294): a de 3.5 a 6, k de 0.3 a 0.8, c de 0 a 0.6 (rangos ilustrativos).

**Qué debe comprenderse**

Que los parámetros entran de forma no lineal y que se minimiza la suma de cuadrados de los residuos.

**Fidelidad**

Los rangos de los deslizadores son ilustrativos; el factor ½ no cambia el minimizador.

## Escena 3 — El modelo se puede aproximar localmente por uno lineal

**Narración**

Aunque el modelo completo sea no lineal, cerca de una elección actual de parámetros podemos aproximar cómo cambian los residuos mediante una expresión lineal. El Jacobiano reúne las sensibilidades: cada columna describe cómo varían los residuos cuando perturbamos uno de los parámetros.

La idea de Gauss–Newton nace aquí. En vez de resolver de una vez el problema no lineal, construimos un problema lineal local y calculamos un paso que reduzca los residuos aproximados. Después actualizamos los parámetros, volvemos a evaluar el modelo y repetimos.

No estamos reemplazando el modelo exponencial por uno lineal para siempre. Estamos usando una aproximación lineal como mapa local para decidir el siguiente movimiento.

**Dirección visual**

Fijar a en su valor actual y dibujar, en el plano (k, c), las curvas de nivel del costo real φ(θ)=½‖r(θ)‖² junto a las del modelo local de Gauss–Newton m(p)=½‖r(θₖ)+Jₖp‖²; mostrar que coinciden cerca de θₖ y se separan al alejarse. En paralelo, mostrar la curva exponencial que cambia al mover el punto. La linealización debe aparecer como una aproximación local que pierde fidelidad al alejarse, no como una identidad global.

**Formulación y datos en pantalla**

r(θ+p)≈r(θ)+Jp, con J_ij=∂r_i/∂θ_j; modelo local m(p)=½‖r(θₖ)+Jₖp‖²; paso de Gauss–Newton: JᵀJp=−Jᵀr.

**Qué debe comprenderse**

Que la aproximación lineal de los residuos es un mapa local, no una identidad global.

**Fidelidad**

La función de residuos va de R³ a R⁵; no tiene un plano tangente dibujable en el espacio de parámetros, por eso se dibuja el costo y su modelo cuadrático.

## Escena 4 — Experimento B: cuando el paso de Gauss–Newton se excede

**Narración**

Ahora cambiamos de experimento para estudiar el comportamiento de un paso numérico. El Experimento B contiene treinta y cinco observaciones sintéticas, generadas con una semilla fija y una curva exponencial conocida. Partimos de una estimación inicial deliberadamente alejada.

Gauss–Newton construye un paso con el Jacobiano en el punto actual. En esta realización, el paso completo es demasiado agresivo: el costo pasa de aproximadamente cuatro coma cincuenta y nueve a más de cincuenta y dos.

No significa que Gauss–Newton siempre empeore el ajuste. Significa que una aproximación local no garantiza que un paso grande mejore la función no lineal real. Debemos evaluar el resultado después de movernos.

**Dirección visual**

Corte visual inequívoco y rótulo «Experimento B · 35 observaciones sintéticas · rng=13». No conservar los cinco puntos del Experimento A en el mismo gráfico. Mostrar t=linspace(0,4,35), generador `2.4e^(−0.75t)+0.35+ruido`, σ=0.04 y p₀=[1.2,0.25,0.1]. Animar el paso GN completo sobre la función objetivo real; indicadores 4.58812→52.9201. Aclarar que es un paso inicial concreto, no la convergencia final ni un comportamiento universal.

**Formulación y datos en pantalla**

Experimento B: semilla 13, t=linspace(0,4,35), y=2.4e^(−0.75t)+0.35+0.04·N(0,1), p₀=(1.2, 0.25, 0.1). Costo inicial 4.58812; paso GN completo → (−0.0685, 1.5041, 2.7555), costo 52.9201.

**Qué debe comprenderse**

Que una aproximación local no garantiza que un paso grande reduzca el costo real.

**Fidelidad**

Paso inicial concreto de esta realización; no es la convergencia final ni un comportamiento universal. Los cinco puntos del Experimento A no aparecen.

## Escena 5 — El mismo Experimento B, ahora con amortiguamiento

**Narración**

Con los mismos treinta y cinco puntos y el mismo punto inicial, Levenberg–Marquardt amortigua el desplazamiento. Añade un término que penaliza pasos demasiado grandes y adapta su intensidad según el acuerdo entre la predicción local y la reducción real del costo.

En esta realización, un paso con mu igual a cero coma uno reduce el costo de cuatro coma cincuenta y nueve a dos coma setenta y cuatro; con mu igual a uno, baja a aproximadamente cero coma cincuenta y cuatro. No significa que aumentar mu siempre mejore el resultado. El parámetro controla el compromiso entre un paso parecido a Gauss–Newton y uno más conservador.

**Dirección visual**

Mantener exactamente la escena/dataset del Experimento B; rotular «mismos 35 puntos y mismo p₀». Volver al mismo estado inicial antes de cada trayectoria; mostrar GN completo y LM con μ=0.1 y μ=1. Evaluar cada punto posterior en la función no lineal real. Costo inicial 4.58812; GN 52.9201; LM μ=0.1 → 2.74403; μ=1 → 0.54453. No dibujar un gradiente de μ monótono ni sugerir que el mayor amortiguamiento sea siempre superior (con μ=3 el costo es 0.725 y con μ=10, 1.568). Las cifras usan (JᵀJ+μI); simulador_gauss_newton.html amortigua con μ·diag(JᵀJ) y usa datos propios, así que no reproduce estos valores.

**Formulación y datos en pantalla**

(JᵀJ+μI)p=−Jᵀr. Desde p₀: μ=0.1 → (1.5060, 0.9369, 1.0422), costo 2.74403; μ=1 → (1.7941, 0.7395, 0.5999), costo 0.54453; μ=3 → costo 0.725; μ=10 → costo 1.568. Ajuste final LM: (2.403887, 0.738314, 0.349615), costo 0.0335814.

**Qué debe comprenderse**

Que el amortiguamiento controla el compromiso entre un paso de Gauss–Newton y uno conservador.

**Fidelidad**

Mismos 35 puntos y mismo p₀; las cifras usan μI, no la escala diagonal del simulador.

## Escena 6 — Volvemos al Experimento A: ajustar no es identificar

**Narración**

Regresemos ahora al Experimento A, las cinco observaciones originales del cuaderno. El ajuste encuentra una amplitud aproximada de cuatro coma setenta, una tasa de cero coma cincuenta y uno y un fondo de cero coma veintinueve. El residuo es pequeño.

Pero la matriz Jacobiana permite una pregunta distinta: ¿los datos distinguen con claridad el efecto de cada parámetro? Si dos columnas del Jacobiano se parecen, cambiar un parámetro puede compensarse cambiando otro. Varias combinaciones producen curvas casi indistinguibles dentro del intervalo observado.

La descomposición en valores singulares del Jacobiano revela esas direcciones de sensibilidad desigual. En este ejemplo, el cociente entre el mayor y el menor valor singular es aproximadamente veinte coma nueve: hay una dirección menos sensible que las demás, pero este número no demuestra una falta extrema de identificabilidad. El ajuste puede ser bueno sin que todos los parámetros estén determinados con la misma precisión.

**Dirección visual**

Regresar explícitamente al rótulo «Experimento A · 5 observaciones». No conservar la curva/costo de B en pantalla. Mostrar ajuste [4.702738,0.512038,0.294305], norma residual≈0.0221368 y valores singulares del Jacobiano [6.247545,1.373571,0.299021]. Señalar que esta condición local ≈20.89 depende de parametrización y escala; interpretarla como sensibilidad desigual moderada, no como falta extrema de identificabilidad. Comparar la curva ajustada con la de θ*+0.1·v₃=(4.6342, 0.5284, 0.3653), donde v₃≈(−0.685, 0.164, 0.710) es la dirección singular débil (σ₃=0.299): en t∈[0,4] se separan como máximo 0.024, mientras que un paso igual en la dirección fuerte v₁ las separa 0.327. La correlación estimada entre k y c es 0.944. No inventar intervalos de confianza.

**Formulación y datos en pantalla**

θ*=(4.702738, 0.512038, 0.294305); ‖r‖≈0.0221368; σ(J)≈(6.247545, 1.373571, 0.299021); κ(J)≈20.89. v₃≈(−0.685, 0.164, 0.710); θ*+0.1·v₃=(4.6342, 0.5284, 0.3653): separación máxima 0.024 en t∈[0,4]; con 0.1·v₁ la separación es 0.327. Correlación estimada k–c: 0.944.

**Qué debe comprenderse**

Que una dirección débil del Jacobiano permite compensar parámetros sin cambiar casi la curva.

**Fidelidad**

κ(J) ≈ 20.89 depende de la parametrización y la escala: indica sensibilidad desigual moderada, no falta extrema de identificabilidad. No se dibujan intervalos de confianza.

## Escena 7 — Los residuos todavía tienen algo que decir

**Narración**

Un número pequeño de error no basta para declarar que el modelo describe bien el fenómeno. Si los residuos dibujan una tendencia, una oscilación o una estructura, quizá la forma exponencial sea insuficiente. Si aparece un valor atípico, el cuadrado puede darle una influencia desproporcionada; una pérdida robusta, como Huber, puede reducir esa influencia, pero solo cuando existe una razón para tratarlo como contaminación de medición.

También debemos revisar escalas, restricciones, punto inicial y criterios de terminación. En SciPy, la biblioteca científica de Python, Levenberg–Marquardt clásico no admite cotas y solo utiliza pérdida lineal; el método reflectivo de región de confianza, llamado te erre efe en SciPy, sí admite cotas y pérdidas robustas como Huber. No son nombres distintos para el mismo algoritmo ni se pueden intercambiar sin mirar las restricciones y la función de pérdida del problema.

**Dirección visual**

Mostrar tres paneles coordinados: curva y observaciones; residuos frente al tiempo; valores singulares del Jacobiano. Introducir el punto atípico con el control «Magnitud del dato atípico» de simulador_gauss_newton.html y su selector de pérdida (L2 o Huber), rotulado como escenario del simulador, sin asignar cifras al Experimento A. Mostrar una comparación breve de residuos cuadrados y Huber, dejando claro que robustez no significa eliminar datos incómodos.

**Formulación y datos en pantalla**

Residuos del Experimento A en θ* (modelo − dato): (−0.0030, 0.0125, −0.0168, 0.0064, 0.0008). simulador_gauss_newton.html: «Magnitud del dato atípico», «Función de pérdida» (L2 o Huber), «Duración observada T». SciPy: method=lm sin cotas y solo loss=linear; method=trf admite cotas y Huber.

**Qué debe comprenderse**

Que los residuos con estructura o un atípico cuestionan el modelo y que el método debe corresponder a las restricciones y a la pérdida.

**Fidelidad**

Robustez no significa eliminar datos incómodos; Huber solo se justifica si hay razón para tratar un dato como contaminación. El atípico pertenece al simulador, no al Experimento A.

## Escena 8 — La respuesta debe incluir sus límites

**Narración**

El ajuste termina con una curva y unos parámetros, pero el análisis no termina ahí. Debemos informar el modelo, los datos utilizados, la inicialización, las restricciones, los residuos, el diagnóstico del Jacobiano y el criterio de validación.

Si los datos solo cubren una ventana corta, no debemos confiar automáticamente en la curva fuera de ella. Extrapolar una exponencial puede producir una historia convincente y equivocada. La pregunta final no es solamente qué parámetros encontró el algoritmo, sino qué parte de esos parámetros está realmente respaldada por las observaciones.

**Dirección visual**

Regresar a los puntos iniciales. Extender la curva hacia t∈[4,12] y desaturarla; dibujar también la curva de θ*+0.2·v₃, casi idéntica en [0,4] pero distinta fuera: en t=12 el ajuste predice 0.304 y la curva alternativa 0.443; la zona medida permanece destacada. Cerrar con una ficha de diagnóstico: ajuste, residuos, Jacobiano, restricciones y validación. La extrapolación debe aparecer como advertencia, no como predicción validada.

**Formulación y datos en pantalla**

Extrapolación: en t=8, ajuste 0.373 y alternativa θ*+0.2·v₃ 0.495; en t=12, 0.304 y 0.443. Ficha: modelo, datos, inicialización, restricciones, residuos, diagnóstico del Jacobiano, validación.

**Qué debe comprenderse**

Que los datos respaldan la curva solo dentro de la ventana observada.

**Fidelidad**

La extrapolación se presenta como advertencia, no como predicción validada.

## Notas de fidelidad y límites

- El modelo es `h(t;a,k,c)=a exp(-k t)+c`; amplitud, tasa de decaimiento y fondo. No se asignan unidades físicas porque el cuaderno no las fija.
- Experimento A (Cuaderno 10): `t=[0,1,2,3,4]`, `y=[5.0,3.1,2.0,1.3,0.9]`; ajuste `[a,k,c]≈[4.702738,0.512038,0.294305]`; norma residual ≈0.0221368; valores singulares de J ≈[6.247545,1.373571,0.299021]; κ(J)≈20.89 para esta parametrización y escala. Dirección singular débil v₃≈(−0.685,0.164,0.710); correlación estimada k–c 0.944.
- Experimento B (Cuaderno 10): semilla 13, `t=linspace(0,4,35)`, `y=2.4 exp(-0.75 t)+0.35+0.04·N(0,1)`, `p₀=[1.2,0.25,0.1]`. Paso GN completo: costo 4.58812 → 52.9201. Pasos amortiguados con `(JᵀJ+μI)`: μ=0.1 → 2.74403; μ=1 → 0.54453; μ=3 → 0.725; μ=10 → 1.568.
- El número de condición del Jacobiano es un diagnóstico local que depende de parametrización y escalas; no es una medida universal de identificabilidad.
- En `scipy.optimize.least_squares`, `method='lm'` no admite cotas y solo acepta `loss='linear'`; `trf` y `dogbox` admiten pérdidas robustas como Huber y cotas. Levenberg–Marquardt también es un método de región de confianza.
- `simulador_gauss_newton.html` (Cuaderno 10) ajusta `c+a·e^(−kt)` con GN y LM, con controles de dato atípico, pérdida L2 o Huber, duración observada e inicio; amortigua con `μ·diag(JᵀJ)` y usa datos propios. `simulador_pca.html` corresponde a V020.
- Los datos son didácticos y sintéticos; el Laboratorio 3 trata regularización lineal y PCA, no ajuste no lineal, que se practica en la Entrega 6.

### Duración orientativa

La narración suma 922 palabras: 6,36 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
