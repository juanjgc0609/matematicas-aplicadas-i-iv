# V020 — Encontrar la dirección que organiza los datos

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U3  
**ID curricular:** `VID-MAIII-U3-03`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 11 — Análisis de componentes principales, covarianza y validación  
**Laboratorio:** Laboratorio 3 — Problemas inversos, regularización y PCA (monitoreo de sensores con PCA)  
**Entregas:** Entrega 7 — Componentes principales y mínimos cuadrados con restricciones  
**Simuladores:** `simulador_pca.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 1027 palabras; 7,08 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Cuando una nube de datos se alarga en una dirección, ¿qué nos está diciendo esa dirección y qué información perdemos al proyectar todo sobre ella? El episodio sigue una misma nube desde su geometría hasta una decisión de reducción dimensional y sus límites.

## Propósito didáctico

Que el estudiante obtenga la primera componente principal como solución de un problema de máximo con restricción, relacione varianza explicada y error de reconstrucción, conecte el análisis de componentes principales con la descomposición en valores singulares de la matriz centrada, decida con criterio entre centrar y estandarizar, aplique una reducción de dimensión sin fuga de información y use la distancia de Mahalanobis y el error de reconstrucción para vigilar un proceso.

## Escena 1 — La nube tiene una dirección favorita

**Narración**

Imagina que cada punto de esta nube representa una observación con dos características. Los puntos no llenan el plano por igual: parecen formar una elipse inclinada. Si tuviéramos que resumir toda la nube con una sola dirección, ¿cuál elegirías?

Podríamos escoger el eje horizontal, el vertical o una diagonal. Pero no queremos elegir a ojo. Buscamos una dirección que conserve la mayor variación posible cuando proyectemos los datos sobre ella. Esa pregunta es el punto de partida del análisis de componentes principales, conocido por su sigla en inglés, pe ce a.

**Dirección visual**

Mostrar una nube sintética de dos variables, sin ejes con unidades físicas inventadas. La nube debe ser alargada y diagonal. Dibujar tres direcciones candidatas de proyección (0°, 90° y la de la primera componente, 36.5°, que se revela después); al proyectar, los puntos dejan sombras sobre cada eje. La dirección más informativa se descubre después, no se ilumina desde el primer cuadro.

**Formulación y datos en pantalla**

Conjunto 1 (Cuaderno 11): semilla 14, 180×2. Varianza proyectada uᵀSu: 2.232 en 0°, 1.336 en 90°, 3.319 en 36.5°.

**Qué debe comprenderse**

Que elegir una dirección de resumen exige un criterio: conservar la mayor variación proyectada.

**Fidelidad**

Datos sintéticos sin unidades físicas; la dirección de 36.5° no se ilumina como respuesta antes de la escena 4.

## Escena 2 — Primero, el centro; después, la variación conjunta

**Narración**

Antes de buscar direcciones, quitamos el desplazamiento medio de cada variable. Centrar significa restar a cada columna su media; no significa cambiar la escala ni borrar la dispersión. Así la nube queda referida a su centro, y podemos estudiar cómo varían juntas las características.

La matriz de covarianza reúne esa información. Su diagonal contiene las varianzas; fuera de la diagonal aparecen las covarianzas. Una covarianza positiva indica que las variables tienden a desviarse en el mismo sentido. Su magnitud, sin embargo, depende de las unidades: no podemos comparar directamente cualquier covarianza como si fuera una medida universal.

**Dirección visual**

La nube se traslada hasta que su centro coincide con el origen, sin cambiar su forma. Luego mostrar la matriz de covarianza como un mapa de cuatro entradas: dos varianzas y dos covarianzas iguales por simetría. No cambiar la nube al centrarla salvo por la traslación.

**Formulación y datos en pantalla**

Media (0.8895, −1.0262). S=Xcᵀ·Xc/(m−1)=[[2.2321, 1.4687],[1.4687, 1.3357]], m=180.

**Qué debe comprenderse**

Que centrar solo traslada y que S reúne varianzas y covarianzas.

**Fidelidad**

La nube no se reescala al centrar; la magnitud de la covarianza depende de las unidades.

## Escena 3 — Correlación: la asociación en una escala común

**Narración**

Si cambiamos una variable de metros a milímetros, su varianza y su covarianza cambian de escala. La correlación normaliza la covarianza mediante las desviaciones estándar y queda entre menos uno y uno. Permite comparar la intensidad y el signo de una asociación lineal sin conservar las unidades originales.

En el experimento del cuaderno, la correlación muestral entre las dos variables es aproximadamente cero coma ochenta y cinco. Es una asociación lineal positiva marcada, pero no demuestra que una variable cause la otra. Tampoco significa que todos los puntos estén sobre una recta.

**Dirección visual**

Mantener la nube y mostrar la correlación como un número conectado a la inclinación elíptica. Cambiar las unidades de un eje y demostrar que la nube se reescala, mientras la correlación no cambia. Evitar representar correlación como causalidad o como una medida de cualquier dependencia no lineal. El reescalado de un eje puede mostrarse con el control «Dispersión en y» de simulador_pca.html, pero sus cifras no son las del cuaderno.

**Formulación y datos en pantalla**

ρ=s₁₂/(s₁s₂)≈0.8506. Tras multiplicar x₁ por 1000: S=[[2.232×10⁶, 1468.7],[1468.7, 1.336]], ρ≈0.8506.

**Qué debe comprenderse**

Que la covarianza depende de las unidades y la correlación no.

**Fidelidad**

El factor 1000 es un cambio de unidad ilustrativo; la correlación no implica causalidad ni mide dependencia no lineal.

## Escena 4 — De la pregunta geométrica a un problema de máximo

**Narración**

Tomemos una dirección unitaria y proyectemos cada punto centrado sobre ella. La varianza de esas proyecciones puede escribirse como una forma cuadrática: la dirección multiplicada por la matriz de covarianza y por la misma dirección.

Queremos maximizar esa cantidad, pero podría hacerse arbitrariamente grande con solo alargar el vector. Por eso imponemos que tenga norma uno. La condición de máximo, obtenida con un multiplicador de Lagrange, conduce a una ecuación de valores propios. La primera componente principal es la dirección propia asociada al mayor valor propio.

Ahora la diagonal inclinada deja de ser una elección visual: es la dirección que maximiza la varianza proyectada bajo la restricción de longitud unitaria.

**Dirección visual**

Animar el vector unitario sobre la elipse de covarianza. Mostrar la longitud de las proyecciones cambiar al girar la dirección. Solo después introducir el problema `max wᵀ S w` sujeto a `wᵀw=1`, y revelar la condición `S w = λ w`. El multiplicador debe surgir de la restricción geométrica, no aparecer como fórmula aislada.

**Formulación y datos en pantalla**

max wᵀSw sujeto a wᵀw=1; Lagrange: Sw=λw. λ₁≈3.3194, λ₂≈0.2483; PC1≈±(0.8037, 0.5950), a 36.5° del eje x₁.

**Qué debe comprenderse**

Que maximizar la varianza proyectada con norma uno conduce a Sw = λw y que la primera componente es el vector propio del mayor valor propio.

**Fidelidad**

El multiplicador surge de la restricción de norma; lo que crece sin cota sin ella es la varianza proyectada, no la dirección.

## Escena 5 — La dirección principal y lo que conserva

**Narración**

En la muestra sintética reproducible del cuaderno, la primera componente explica aproximadamente el noventa y tres por ciento de la varianza total; la segunda explica el siete por ciento restante. Al proyectar sobre la primera dirección, conservamos la mayor parte de la variación medida en esta muestra.

Pero reducir dos coordenadas a una no es gratis. Los puntos dejan de ser idénticos a los originales: perdemos la componente perpendicular. La proporción de varianza explicada resume cuánta dispersión se conserva, mientras que el error de reconstrucción mide cuánto nos alejamos al reconstruir los puntos desde la dimensión reducida. Con datos centrados y la norma de Frobenius, las dos están ligadas: el cuadrado del error relativo es la fracción de varianza que no se explica.

**Dirección visual**

Mostrar la nube real del experimento semillado, su eje principal y las proyecciones sobre esa recta. Reconstruir cada punto como su proyección; los segmentos perpendiculares revelan la información perdida. Presentar 93.04 % de varianza explicada y error relativo de reconstrucción de rango uno ≈0.2638 = √(1−0.9304); aclarar que miden cosas distintas pero se determinan una a la otra.

**Formulación y datos en pantalla**

PVE=(0.9304, 0.0696). Error relativo de Frobenius de rango 1: e_rel≈0.2638=√(1−0.9304), es decir e_rel²=1−PVE₁.

**Qué debe comprenderse**

Que la varianza explicada y el error de reconstrucción miden cosas distintas pero se determinan mutuamente.

**Fidelidad**

Resultados de esta muestra sintética concreta.

## Escena 6 — La SVD llega a la misma dirección desde los datos

**Narración**

Hay otra ruta para obtener las componentes. En lugar de formar primero la matriz de covarianza y diagonalizarla, podemos aplicar la descomposición en valores singulares, ese uve de, a la matriz de datos ya centrada.

Los vectores singulares derechos dan las direcciones principales; los cuadrados de los valores singulares, divididos por el número apropiado de grados de libertad, se relacionan con los valores propios de la covarianza. Esta conexión no es una coincidencia: la matriz de covarianza se construye precisamente con el producto de la traspuesta de la matriz centrada por la propia matriz centrada, dividido por el número de observaciones menos uno.

Calcular la SVD directamente puede ser numéricamente preferible cuando formar la covarianza elevaría el número de condición al cuadrado. Diagonalización y SVD están relacionadas, pero no deben confundirse como si fueran la misma operación sobre cualquier matriz.

**Dirección visual**

Dividir la pantalla en dos rutas: `S = Xcᵀ Xc/(m−1)` seguido de diagonalización; y `Xc = U Σ Vᵀ` seguido de vectores singulares derechos. Ambas rutas deben converger visualmente en la misma primera dirección, salvo el signo arbitrario del vector. La animación debe indicar que la equivalencia es entre PCA y la SVD de la matriz centrada.

**Formulación y datos en pantalla**

S=Xcᵀ·Xc/(m−1) → Sw=λw; Xc=UΣVᵀ → columnas de V. σᵢ=√((m−1)λᵢ): σ≈24.38 y 6.67 (m−1=179). κ(Xc)≈3.656, κ(S)≈13.37=κ(Xc)².

**Qué debe comprenderse**

Que los vectores singulares derechos de Xc son las componentes principales y que la ruta por SVD evita elevar al cuadrado la condición.

**Fidelidad**

La equivalencia es entre PCA y la SVD de la matriz centrada; diagonalización y SVD no son la misma operación sobre cualquier matriz.

## Escena 7 — Centrar no es lo mismo que estandarizar

**Narración**

¿Qué ocurre si las variables están en escalas muy distintas? Centrar elimina la media; estandarizar también divide cada variable por su desviación estándar. Esto puede ser apropiado si las unidades son arbitrarias o si queremos dar peso comparable a cada característica. Pero puede ser incorrecto si las escalas contienen información física importante.

En el mismo experimento, la primera componente explica alrededor del noventa y tres por ciento al trabajar con las variables centradas; después de estandarizar, la proporción cambia ligeramente, a uno más la correlación, sobre dos, y en dos variables la primera dirección queda siempre en la diagonal, sea cual sea la correlación. No existe una opción universalmente correcta: debemos justificar qué geometría queremos analizar.

**Dirección visual**

Mostrar lado a lado la nube centrada y la nube estandarizada, con escalas explícitas. En el conjunto del cuaderno, los valores propios de la covarianza son aproximadamente 3.3194 y 0.2483; las proporciones, 93.04 % y 6.96 %. Para la matriz de correlación, las proporciones son aproximadamente 92.53 % y 7.47 %. PC1 estandarizada = (0.7071, 0.7071) exactamente; con más de dos variables no ocurre en general. Aclarar que la comparación es para esta muestra concreta.

**Formulación y datos en pantalla**

Centrado: λ≈(3.3194, 0.2483), PVE=(93.04 %, 6.96 %). Estandarizado (matriz de correlación): PVE=((1+ρ)/2, (1−ρ)/2)=(92.53 %, 7.47 %); PC1=(0.7071, 0.7071) para cualquier ρ.

**Qué debe comprenderse**

Que estandarizar cambia la geometría que se analiza y que en dos variables fija la primera dirección en la diagonal.

**Fidelidad**

La dirección a 45° es propia del caso de dos variables; con más variables no ocurre en general. No se recomienda estandarizar siempre.

## Escena 8 — Reducir dimensión sin fugas de información

**Narración**

PCA organiza la variabilidad; no descubre por sí sola las causas. Y cuando se usa con datos futuros, aparece un riesgo más sutil. Si calculamos la media, la escala y las componentes con todos los datos y después medimos el desempeño sobre una parte de ellos, la evaluación ya conocía esas observaciones. Eso es una fuga de información. En un ejemplo de cuarenta registros y treinta variables, el error de reconstrucción en datos nuevos es uno coma cero cinco cuando el modelo se ajusta solo con entrenamiento, pero parece de cero coma ocho cinco si se ajusta con todo. La cifra con fuga es optimista y no describe lo que pasará con datos que el modelo no ha visto.

**Dirección visual**

Transición explícita de conjunto: retirar el plano 2D y mostrar la tarjeta «40 registros × 30 variables; 20 de entrenamiento y 20 nuevos». Dos flujos paralelos: arriba, escalador y PCA ajustados solo con entrenamiento y aplicados a los datos nuevos; abajo, ajustados con todos los datos. Dos barras comparan los errores de reconstrucción 1,055 y 0,853.

**Formulación y datos en pantalla**

Cuaderno 11, §5: 40×30, 20/20, escalador y PCA de dos componentes en un Pipeline; error medio cuadrático de reconstrucción en los datos nuevos: 1,055 (ajuste honesto) frente a 0,853 (con fuga).

**Qué debe comprenderse**

Que todos los pasos aprendidos se ajustan solo con entrenamiento; la fuga produce una evaluación optimista.

**Fidelidad**

Datos sintéticos del cuaderno, sin relación con el Conjunto 1. No generalizar el tamaño de la diferencia: depende de la relación entre observaciones y variables.

## Escena 9 — Vigilar un proceso; una componente no es una causa

**Narración**

Las componentes también sirven para vigilar. La distancia de Mahalanobis mide cada desviación en unidades de la dispersión de los datos en su dirección. Un punto a tres coma tres unidades de la media, pero a lo largo de la tendencia, es normal; otro a solo uno coma seis cinco unidades, pero en la dirección de menor variación, rompe la correlación y se marca como atípico. El umbral se toma de los propios datos: el valor que solo supera el uno por ciento de ellos. En un proceso con seis sensores, un sensor descalibrado dos grados y medio pasa casi inadvertido para la distancia dentro de las componentes, pero el error de reconstrucción lo detecta en el noventa y cuatro por ciento de los registros. Aun así, una componente principal sigue siendo una dirección de variación, no una causa.

**Dirección visual**

Vuelve la nube del Conjunto 1 con elipses de nivel de D² alineadas con las componentes. Dos puntos destacados: uno lejano sobre el eje largo, dentro de la elipse del umbral, y uno cercano sobre el eje corto, fuera de ella. Luego dos gráficos de control apilados, T² y Q, con su línea de umbral; una línea vertical marca la descalibración y los puntos de Q saltan por encima del umbral. Cierre con la frase de que una componente es una dirección de variación, no una causa.

**Formulación y datos en pantalla**

D²=(x−x̄)ᵀS⁻¹(x−x̄); Conjunto 1: x=(3,5; 1,0) con distancia euclidiana 3,30 y D²=3,31 (normal); x=(−0,1; 0,3) con distancia 1,65 y D²=11,02 (atípico); umbral = percentil 99 de D² en los datos de referencia ≈8,23. Proceso de seis sensores, k=2, descalibración de +2,5 °C en T salida: falsas alarmas T² 0 % y Q 2 %; detección T² 4 % y Q 94 %.

**Qué debe comprenderse**

Que Mahalanobis mide distancia teniendo en cuenta escalas y correlaciones, y que el error de reconstrucción detecta rupturas de la correlación.

**Fidelidad**

Umbrales empíricos (percentil 99 de los datos de referencia), como en el Cuaderno 11, §4; no son reglas universales de descarte. Datos sintéticos del cuaderno.

## Notas de fidelidad y límites

- Conjunto 1 (Cuaderno 11): `rng=np.random.default_rng(14)`, media `[1,-1]`, covarianza generadora `[[2.5,1.6],[1.6,1.4]]`, 180 observaciones. Media muestral ≈[0.88947,−1.02615]; `S=[[2.23209,1.46869],[1.46869,1.33567]]`; correlación ≈0.85060; valores propios ≈[3.31944,0.24832]; varianza explicada ≈[0.93040,0.06960]; PC1 ≈[−0.80371,−0.59503] (signo arbitrario), a 36.5° del eje x₁; error relativo de Frobenius de rango uno ≈0.26382 = √(1−0.93040).
- La covarianza es `S = Xcᵀ Xc / (m−1)`; `Xc Xcᵀ` es la matriz de Gram de 180×180, no la covarianza.
- Para la matriz de correlación, las proporciones son (1+ρ)/2 ≈ 0.92530 y 0.07470, y PC1 = (0.7071, 0.7071) para cualquier ρ cuando hay dos variables.
- Validación sin fuga (Cuaderno 11, §5): 40×30, 20 de entrenamiento y 20 nuevos; error de reconstrucción 1,055 con ajuste honesto y 0,853 con fuga.
- Vigilancia (Cuaderno 11, §4): umbral de Mahalanobis = percentil 99 en los datos de referencia ≈8,23; proceso de seis sensores con k=2 y descalibración de +2,5 °C: T² detecta 4 %, Q detecta 94 %.
- PCA explica varianza lineal, no causalidad ni importancia física. Si hay valores propios repetidos, la base dentro del subespacio no es única.
- La distancia de Mahalanobis requiere covarianza invertible o pseudoinversa/regularización; el umbral se fija con los datos de referencia.
- `simulador_pca.html` usa 108 puntos, var(x)=1 y controles ρ y dispersión en y; no reproduce las muestras del cuaderno.
- El Laboratorio 3 monitorea sensores con PCA y detecta una falla; la narración no le atribuye actividades.

### Duración orientativa

La narración suma 1027 palabras: 7,08 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
