# V012 — Sumar una región, no una línea: integrales dobles, triples y Jacobianos

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U3  
**ID curricular:** `VID-MAII-U3-01`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 9 — Integrales dobles sobre rectángulos; Cuaderno 10 — Integrales dobles sobre regiones generales; Cuaderno 11 — Integrales triples y cambio de variables  
**Laboratorio:** Laboratorio 3 — Masa de un lote cilíndrico con densidad variable  
**Entregas:** Entrega 6 — Integrales dobles; Entrega 7 — Integrales triples, cambio de variables y área de superficies  
**Simuladores:** `simulador_integracion_multiple.html`; `simulador_integrales_dobles_regiones.html`; `simulador_integrales_triples_cambio.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 732 palabras; 5,05 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo acumulamos una cantidad distribuida sobre una región o un volumen, y cómo cambia la descripción cuando cambiamos de coordenadas?

## Propósito didáctico

Interpretar integrales dobles y triples como acumulación sobre regiones y volúmenes; construir límites, cambiar el orden de integración y comprender el Jacobiano en coordenadas polares, cilíndricas y esféricas.

## Escena 1 — De una curva a una superficie de pequeños aportes

**Intención narrativa**

Abrir con acumulación en una región bidimensional.

**Narración**

En una integral de una variable sumábamos pequeñas contribuciones a lo largo de un intervalo. Ahora la cantidad está distribuida sobre una región del plano: puede ser densidad de masa, carga o una altura que queremos acumular. Ya no usamos pequeños segmentos, sino pequeñas celdas de área. Cada celda aporta aproximadamente el valor de la función en ella multiplicado por su área. Si la función representa densidad superficial, el producto es una pequeña masa; si representa una altura no negativa, la suma aproxima el volumen bajo la superficie. La integral doble aparece cuando refinamos esa suma y el tamaño de las celdas tiende a cero bajo las condiciones de integrabilidad apropiadas.

**Dirección visual**

Una región rectangular se cubre con celdas. Sobre cada celda aparece una pequeña columna de altura f(x,y); los prismas se suman y el volumen aproximado se acerca a una superficie acumulada. La figura mantiene área y altura visualmente diferenciadas.

**Formulación y datos en pantalla**

∬_R f(x,y)dA ≈ Σᵢⱼ f(xᵢ*,yⱼ*) ΔAᵢⱼ.

**Qué debe comprenderse**

La integral doble suma contribuciones sobre área, no a lo largo de una línea.

**Fidelidad**

La integral doble puede representar volumen bajo una superficie o una cantidad distribuida; el significado de f y dA depende del modelo.

## Escena 2 — Refinar la malla y acumular

**Intención narrativa**

Mostrar suma de Riemann doble y un ejemplo rectangular.

**Narración**

Si dividimos la región en celdas más pequeñas, la suma representa mejor la variación de la función dentro de cada una. La precisión mejora al refinar la partición cuando se cumplen las condiciones de integrabilidad. En un rectángulo podemos organizar la suma en filas y columnas, y la integral se escribe como una integral iterada. La variable interior recorre una dirección mientras la exterior fija la posición de cada corte. Si las hipótesis de Fubini se cumplen, el cálculo iterado representa la misma integral doble; no es una aproximación distinta ni una nueva región. Probemos con una función sencilla para que el volumen no sea solo una imagen.

**Dirección visual**

Una partición 2×2 se refina a 4×4 y 8×8. Los prismas cambian de altura según f=x²+y². Se usa el punto medio de cada celda (como en el Cuaderno 9): 2×2 → 1.125; 4×4 → 1.28125; 8×8 → 1.3203125; exacto 4/3≈1.3333; los rectángulos de la región se mantienen fijos.

**Formulación y datos en pantalla**

R=[−1,1]×[0,1], f=x²+y². ∬_R f dA = ∫₀¹∫₋₁¹(x²+y²)dxdy=4/3.

**Qué debe comprenderse**

Una integral iterada calcula la misma acumulación usando primero una variable y luego la otra.

**Fidelidad**

Resultado exacto 4/3. No interpretar la suma finita como exacta; el punto de muestra influye en la aproximación.

## Escena 3 — Cuando la región no es un rectángulo

**Intención narrativa**

Construir límites variables a partir de la geometría.

**Narración**

En una región general, los límites no son siempre constantes. Pensemos en el triángulo delimitado por el eje horizontal, la recta ye igual a equis y la recta vertical equis igual a pi medios. Si recorremos primero en vertical, para cada equis, la variable ye va desde cero hasta equis. La figura determina los límites; no debemos inventarlos mirando solamente la fórmula. Dibujar la región antes de integrar suele ser la decisión más importante.

**Dirección visual**

Se construye el triángulo con tres bordes. Una línea vertical se desliza desde x=0 a π/2 y muestra cómo el segmento interior va de y=0 a y=x. Se resaltan por separado el límite exterior y el interior.

**Formulación y datos en pantalla**

D={(x,y):0≤y≤x≤π/2}; ∬_D 1 dA=∫₀^{π/2}∫₀^x 1 dy dx=π²/8.

**Qué debe comprenderse**

Los límites de integración son una descripción geométrica de la región.

**Fidelidad**

Integral de 1 = área de la región. Mantener el dominio cerrado y los límites no negativos. Ejemplo de área propio del video; el Cuaderno 10 integra x³y+cos x sobre el mismo triángulo.

## Escena 4 — Cambiar el orden sin cambiar la región

**Intención narrativa**

Mostrar inversión de Fubini con el mismo triángulo y límites correctos.

**Narración**

Ahora recorramos exactamente el mismo triángulo desde el otro sentido. En vez de fijar equis y movernos verticalmente, fijamos ye y avanzamos horizontalmente. Para cada valor de ye, equis comienza en ye y termina en pi medios. El dibujo no cambia; cambian los límites y el orden de las integrales. Esa es la idea de Fubini: bajo las hipótesis adecuadas, distintas integrales iteradas calculan la misma integral doble.

**Dirección visual**

Se mantiene un contorno fijo del triángulo y se cambia la familia de cortes: primero líneas verticales y luego horizontales. Los límites antiguos se apagan y los nuevos aparecen en la misma región. Una superposición muestra que ambas sumas cubren exactamente el mismo dominio.

**Formulación y datos en pantalla**

∫₀^{π/2}∫₀^x 1 dy dx = ∫₀^{π/2}∫_y^{π/2}1 dx dy = π²/8.

**Qué debe comprenderse**

Cambiar el orden significa cambiar la descripción de la región, no cambiar la región.

**Fidelidad**

Las dos expresiones corresponden a la misma región. Fubini requiere integrabilidad apropiada; no intercambiar límites sin reescribir el dominio.

## Escena 5 — En coordenadas polares, el área pequeña no mide lo mismo

**Intención narrativa**

Derivar el Jacobiano polar desde la geometría local.

**Narración**

Un disco o una región circular se describe con más naturalidad usando radio y ángulo. Pero un pequeño rectángulo en las coordenadas erre y theta no se transforma en un rectángulo del mismo tamaño en el plano: se convierte en un sector curvo. Su ancho radial es de erre, y su longitud angular es aproximadamente erre por de theta. Por eso el área local es erre, de erre, de theta. El factor erre no es un adorno de la fórmula: mide cómo cambia el área al cambiar de coordenadas.

**Dirección visual**

Una celda pequeña en el plano r–θ se transforma en un sector anular. Se amplía la pieza y se muestra el lado radial dr y el arco r dθ. La celda se aproxima por un rectángulo local; aparece el factor r.

**Formulación y datos en pantalla**

dA=r dr dθ; |J|=r. Área del disco radio 2: ∫₀^{2π}∫₀² r dr dθ=4π.

**Qué debe comprenderse**

El Jacobiano mide la escala local de área inducida por el cambio de variables.

**Fidelidad**

Polares con r≥0 y θ en [0,2π) para el disco. El valor absoluto del Jacobiano es r.

## Escena 6 — En tres dimensiones, la celda se vuelve volumen

**Intención narrativa**

Extender la acumulación a integrales triples y coordenadas.

**Narración**

Si la cantidad está distribuida en un volumen, cada pequeña celda aporta densidad por volumen. Una integral triple acumula esas contribuciones. En una caja, los límites pueden ser constantes y la geometría sencilla. En otras regiones podemos usar coordenadas cilíndricas o esféricas. La elección no es cosmética: busca que los límites y la función se describan con menos complejidad.

**Dirección visual**

Una caja unidad se discretiza en pequeños voxels; cada voxel contribuye. Después la caja se transforma visualmente en cilindro y esfera con etiquetas de coordenadas, manteniendo la idea de volumen local.

**Formulación y datos en pantalla**

∭_V f(x,y,z)dV. Ejemplo de caja unidad: ∭_[0,1]^3 (x+2y+3z)² dV=61/6.

**Qué debe comprenderse**

Una integral triple acumula cantidades sobre volumen mediante sumas de pequeños voxels.

**Fidelidad**

El valor 61/6 corresponde al integrando y dominio indicados. No atribuirle masa física sin densidad/unidades.

## Escena 7 — Cilíndricas y esféricas reorganizan el volumen

**Intención narrativa**

Explicar Jacobianos r y ρ² sin convertirlo en lista de fórmulas.

**Narración**

En coordenadas cilíndricas, una capa angular y radial arrastra una longitud de arco erre de theta y una altura de zeta; por eso aparece el factor erre. En coordenadas esféricas, el pequeño bloque tiene dos direcciones angulares y una radial: el volumen local lleva el factor ro al cuadrado por seno de fi, cuando el ángulo fi se mide desde el eje zeta. Los factores cambian porque las coordenadas estiran el espacio de manera distinta en cada posición.

**Dirección visual**

Dos pequeños volúmenes diferenciales se construyen físicamente: sector cilíndrico y cuña esférica. Se etiqueta la convención angular φ desde el eje z; una mini brújula indica qué ángulo es polar y cuál azimutal.

**Formulación y datos en pantalla**

Cilíndricas: dV=r dr dθ dz. Esféricas: dV=ρ² sinφ dρ dφ dθ, con φ desde +z.

**Qué debe comprenderse**

Los Jacobianos reflejan cuánto cambia el elemento de volumen en cada sistema de coordenadas.

**Fidelidad**

Usar la convención estándar: φ polar desde eje z; θ azimutal en el plano xy. Si se usa otra convención, debe declararse.

## Escena 8 — El Jacobiano es la versión local del cambio de escala

**Intención narrativa**

Conectar el determinante Jacobiano con una transformación general.

**Narración**

En el plano, dos vectores pequeños que salen de un punto se transforman aproximadamente mediante la matriz Jacobiana. Esa matriz convierte un pequeño cuadrado en un paralelogramo local. El valor absoluto de su determinante mide el factor de área. En tres dimensiones, la misma idea mide el factor de volumen. Esa es la razón general por la que el cambio de variables multiplica el integrando por el valor absoluto del determinante jacobiano.

**Dirección visual**

Una transformación curva se aproxima cerca de un punto por su linealización. Una celda pequeña se convierte en paralelogramo y luego en una caja deformada en 3D. El determinante se resalta como cociente entre áreas o volúmenes locales.

**Formulación y datos en pantalla**

∫_D f(x)dx=∫_{D*} f(T(u)) |det DT(u)| du, bajo hipótesis de transformación apropiadas.

**Qué debe comprenderse**

El Jacobiano generaliza los factores r y ρ²sinφ.

**Fidelidad**

T debe ser suficientemente regular e invertible en la región, salvo conjuntos de medida nula según el teorema utilizado. Usar valor absoluto.

## Escena 9 — Elegir coordenadas también es parte de resolver

**Intención narrativa**

Cerrar con criterios de elección y transferencia al laboratorio.

**Narración**

Una buena integral empieza con una buena descripción de la región. Si los límites son simples en vertical, integra en ese orden; si son más sencillos en horizontal, invierte el orden. Si aparecen círculos, prueba polares. Si la simetría es cilíndrica o esférica, usa esas coordenadas y su Jacobiano. En el Laboratorio tres tendrás que explicar por qué elegiste una región, un orden y un sistema de coordenadas; no solo calcular una cifra.

**Dirección visual**

Se muestran tres regiones y tres descripciones: rectángulo, triángulo y disco/esfera. Cada una se conecta a una estrategia adecuada. El episodio termina con una región sin resolver y una pregunta: ¿qué sistema simplifica de verdad sus límites?

**Formulación y datos en pantalla**

Decisión según geometría: cartesiano, polar, cilíndrico o esférico; orden de integración guiado por la región.

**Qué debe comprenderse**

El estudiante debe justificar la representación antes de evaluar la integral.

**Fidelidad**

No ofrecer una regla mecánica universal; la decisión depende de dominio, integrando y objetivo.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
