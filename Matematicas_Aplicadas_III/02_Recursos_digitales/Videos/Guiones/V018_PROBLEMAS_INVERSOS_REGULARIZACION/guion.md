# V018 — Reconstruir lo que los datos ya no distinguen

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U3  
**ID curricular:** `VID-MAIII-U3-01`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 09 (problemas inversos y regularización)  
**Laboratorio:** Laboratorio 3 — Problemas inversos, regularización y PCA (deconvolución de un perfil térmico con TSVD, Tikhonov, curva L y discrepancia)  
**Entregas:** Entrega 6 — Problemas inversos, regularización y ajuste no lineal  
**Simuladores:** `simulador_regularizacion.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 943 palabras; 6,50 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Si el proceso de observación casi borra una parte de la información, ¿podemos recuperarla sin amplificar el ruido? La respuesta obliga a cambiar qué significa «mejor solución».

## Propósito didáctico

Que el estudiante explique, con la descomposición en valores singulares, por qué invertir un operador con direcciones débiles amplifica el ruido, formule la regularización de Tikhonov como compromiso explícito entre ajuste y una hipótesis previa, interprete el factor de filtrado y la curva L sin convertirlos en reglas automáticas, y reconozca las hipótesis del gradiente conjugado.

## Escena 1 — La inversión amplifica lo que apenas se midió

**Narración**

Imagina que dos componentes de una señal atraviesan un sistema. La primera sale casi intacta; la segunda queda reducida a una centésima de su tamaño. Después medimos la salida con un pequeño error.

Si queremos reconstruir la entrada, dividimos cada componente por el factor con que fue atenuada. En la dirección fuerte, el cálculo es inocuo. En la débil, el ruido también se divide por una centésima: se multiplica por cien.

La inversión ha recuperado una señal, pero también ha amplificado una perturbación. ¿Cómo distinguimos lo que realmente estaba en la entrada de lo que llegó por el ruido?

**Dirección visual**

Usar el sistema diagonal A=diag(1,0.01). Mostrar x verdadero [1,1], salida sin ruido [1,0.01] y salida observada [1,0.015] tras añadir ruido 0.005 en la componente débil. El ejemplo es sintético y determinista, no una medición física.

**Formulación y datos en pantalla**

A=diag(1, 0.01); x verdadero=[1,1]; salida sin ruido [1, 0.01]; ruido η=[0, 0.005]; b=[1, 0.015]; inversión directa A⁻¹b=[1, 1.5]: el ruido 0.005 se convierte en 0.5.

**Qué debe comprenderse**

Que dividir por un factor pequeño amplifica en la misma proporción cualquier perturbación.

**Fidelidad**

Ejemplo sintético y determinista; no es una medición física.

## Escena 2 — Qué hace inverso a un problema

**Narración**

En un problema directo conocemos el estado y predecimos lo que observaríamos. En uno inverso conocemos las observaciones e intentamos reconstruir el estado o la causa que las produjo.

En forma discreta, escribimos A por equis aproximadamente igual a be. La matriz A representa el proceso de observación; equis es lo desconocido; be son los datos; y el término de error reúne ruido y discrepancias del modelo.

Un problema está bien planteado si existe solución, es única y depende continuamente de los datos. Los problemas inversos pueden fallar en cualquiera de esas condiciones. Incluso cuando una solución única existe, puede ser tan sensible que pequeñas variaciones de be cambien mucho equis.

**Dirección visual**

Mostrar el flujo estado → operador → observación y luego el intento de invertirlo. Separar las tres propiedades de Hadamard: existencia, unicidad y estabilidad respecto de los datos. Evitar afirmar que todo problema inverso es necesariamente imposible o inestable.

**Formulación y datos en pantalla**

Ax ≈ b, con b = Ax + η. Hadamard: existe solución, es única, depende continuamente de los datos.

**Qué debe comprenderse**

Que un problema inverso puede fallar en existencia, unicidad o estabilidad, y que la estabilidad es la que aquí falla.

**Fidelidad**

No se afirma que todo problema inverso sea imposible o inestable.

## Escena 3 — Los valores singulares revelan las direcciones débiles

**Narración**

La descomposición en valores singulares permite ver el problema por direcciones. Cada vector singular derecho representa una dirección de entrada; el valor singular correspondiente indica cuánto sobrevive al pasar por el operador.

Cuando un valor singular es grande, esa componente llega a la observación con fuerza. Cuando es pequeño, la información queda muy atenuada. Al invertir, dividiríamos por ese número pequeño y amplificaríamos también el ruido que haya caído en esa dirección.

En el ejemplo, los factores son uno y cero coma cero uno. La segunda dirección es cien veces más débil. Con una perturbación de cero coma cero cero cinco, la reconstrucción directa devuelve una segunda componente de uno coma cinco, aunque el valor verdadero era uno.

**Dirección visual**

Representar dos modos con barras de atenuación en escala logarítmica (1 y 0.01); no usar una elipse, porque un semieje de 0.01 sería invisible. Tras la inversión, amplificar solo la dirección débil y mostrar simultáneamente señal verdadera y perturbación. La animación debe distinguir atenuación física/modelada de ruido de medición.

**Formulación y datos en pantalla**

σ₁=1, σ₂=0.01; componente débil reconstruida (0.01 + 0.005)/0.01 = 1.5 frente al valor verdadero 1.

**Qué debe comprenderse**

Que el valor singular indica cuánto sobrevive cada dirección y que invertir divide también el ruido.

**Fidelidad**

Se distingue la atenuación del modelo del ruido de medición.

## Escena 4 — El mejor ajuste no siempre es la solución más creíble

**Narración**

Si minimizamos únicamente el desacuerdo con los datos, la solución puede utilizar componentes enormes para explicar variaciones que en realidad son ruido. Necesitamos introducir una preferencia adicional: por ejemplo, evitar soluciones de norma demasiado grande o penalizar oscilaciones entre componentes vecinas.

La regularización de Tikhonov formaliza ese compromiso. Minimiza la suma de dos términos: el error de ajuste y una penalización sobre la solución. Un parámetro lambda controla cuánto pesa esa preferencia, y la matriz L define qué característica se penaliza.

Si L es la identidad, penalizamos la norma de equis. Si L representa diferencias, penalizamos cambios entre componentes. La elección de L expresa una hipótesis sobre las soluciones que consideramos razonables.

**Dirección visual**

Construir una función objetivo con dos capas: fidelidad a los datos y penalización. Mostrar que L=I y la matriz de diferencias L=[[−1,1]] (penaliza x₂−x₁) representan preferencias distintas. No presentar la regularización como una corrección neutral: introduce información previa.

**Formulación y datos en pantalla**

min_x ‖Ax−b‖₂² + λ²‖Lx‖₂². L=I penaliza ‖x‖₂; L=[[−1,1]] penaliza la diferencia x₂−x₁. Ecuaciones normales regularizadas (AᵀA+λ²LᵀL)x_λ=Aᵀb.

**Qué debe comprenderse**

Que regularizar introduce información previa y que L codifica qué soluciones se consideran razonables.

**Fidelidad**

La regularización no es una corrección neutral; el título no sugiere que la solución más pequeña sea la mejor.

## Escena 5 — Qué hace lambda a cada dirección

**Narración**

Para L igual a la identidad, cada componente queda multiplicada por un factor de filtrado: sigma al cuadrado dividido por sigma al cuadrado más lambda al cuadrado. En lugar de dividir el dato por sigma, dividimos por sigma y multiplicamos por ese factor. Si sigma es mucho mayor que lambda, el factor vale casi uno y la componente se conserva; si sigma es mucho menor, el factor vale casi cero y la componente se atenúa.

Volvamos al ejemplo. La solución sin regularizar reconstruye uno y uno coma cinco. Con lambda igual a cero coma cero cero cinco, la segunda componente baja a uno coma dos. Con lambda igual a cero coma cero dos, cae a cero coma tres.

Una regularización más fuerte reduce la norma de la solución, pero puede borrar parte de la señal verdadera. No existe un valor de lambda que sea mejor para todos los datos.

**Dirección visual**

Animar el control lambda y mantener tres curvas sincronizadas: solución, residuo y norma. Para el ejemplo del guion, mostrar `x̂=(1,1.5)` sin regularizar; con λ=0.005, `xλ≈(0.999975,1.2)`; con λ=0.02, `xλ≈(0.999600,0.3)`. Factores de filtrado de la componente débil: f=0.8 con λ=0.005 y f=0.2 con λ=0.02. No ocultar que el segundo caso ya está sobre-regularizado respecto del x verdadero sintético. Estas cifras usan la convención λ²‖x‖² y σ₂=0.01 del guion y del Cuaderno 09; no se obtienen con simulador_regularizacion.html, que usa λ‖x‖² y σ₂=0.08. Renderizar desde el script de verificación, no desde el simulador.

**Formulación y datos en pantalla**

x_λ=Σ fᵢ(uᵢᵀb/σᵢ)vᵢ, con factor de filtrado fᵢ=σᵢ²/(σᵢ²+λ²); coeficiente fᵢ/σᵢ=σᵢ/(σᵢ²+λ²). λ=0: x=(1, 1.5). λ=0.005: f₂=0.8, x_λ≈(0.999975, 1.2), ‖Ax−b‖≈0.0030. λ=0.02: f₂=0.2, x_λ≈(0.999600, 0.3), ‖Ax−b‖≈0.012.

**Qué debe comprenderse**

Que el factor de filtrado conserva las direcciones fuertes y atenúa las débiles, y que demasiado λ borra señal verdadera.

**Fidelidad**

Convención λ²‖x‖² del Cuaderno 09; simulador_regularizacion.html usa λ‖x‖² y otro operador, por lo que no reproduce estas cifras.

## Escena 6 — La curva L muestra el compromiso, no una respuesta automática

**Narración**

La pregunta ya no es solo qué valor reduce más el residuo. Un lambda pequeño deja pasar la amplificación en la dirección débil; uno grande puede suavizar tanto la solución que borra estructura verdadera.

Para visualizar el compromiso, construimos una curva L: para varios valores de lambda calculamos la norma del residuo y la norma de la solución regularizada. En este ejemplo didáctico usamos el mismo operador diagonal, el mismo vector observado y L igual a la identidad. Los puntos se generan con un cálculo reproducible propio para el video; no son una gráfica ya producida por el cuaderno.

El codo sugiere una región de compromiso, pero no elige lambda por sí solo. El principio de discrepancia necesita una estimación del ruido; la validación necesita datos reservados. Una decisión defendible declara el operador L, la malla de lambda, ambas normas y el criterio utilizado.

**Dirección visual**

La curva L se genera con el script `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/generar_curva_l.py` y los datos `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/curva_l.csv`. Usar L=I, A=diag(1,0.01), x_true=[1,1], ruido η=[0,0.005], b=[1,0.015] y nueve valores λ logarítmicos desde 10⁻⁴ hasta 1. Graficar en ejes log-log `||Axλ−b||₂` frente a `||xλ||₂`; animar el recorrido de puntos al aumentar λ y destacar visualmente el cambio de régimen. El codo se rotula como región orientativa, nunca como regla exacta. Separar en otro panel el principio de discrepancia y la validación; no atribuir la curva al output original del Cuaderno 09. Con este operador 2×2 no aparece una L clásica (no hay rama vertical porque el residuo tiende a cero): la curva es un escalón con máxima curvatura cerca de λ≈0.04. Declarar las escalas de ambos ejes y no exagerar el codo; si se quiere una L típica, usar el problema de 30 componentes del Cuaderno 09 (σ=geomspace(1,0.01,30), ruido 0.015, semilla 7).

**Formulación y datos en pantalla**

A=diag(1,0.01), b=[1,0.015], L=I, λ=logspace(−4,0,9). log₁₀‖Ax_λ−b‖ de −5.82 a −0.30 (5.5 décadas); log₁₀‖x_λ‖ de 0.256 a −0.301 (0.56 décadas). Máxima curvatura cerca de λ≈0.04 (0.037).

**Qué debe comprenderse**

Que la curva muestra el intercambio entre residuo y tamaño de la solución, y que elegir λ exige un criterio declarado.

**Fidelidad**

Con este operador 2×2 la curva es un escalón, no una L clásica; las escalas de ambos ejes se declaran y el codo no se exagera. Cálculo editorial propio, no salida del Cuaderno 09.

## Escena 7 — Sistemas grandes y gradiente conjugado

**Narración**

Cuando el sistema es muy grande y disperso, resolverlo mediante una factorización completa puede ser costoso. El cuaderno presenta el gradiente conjugado como extensión para matrices simétricas definidas positivas.

El método construye aproximaciones sucesivas utilizando direcciones conjugadas y puede resolver el sistema sin formar una inversa. Pero la condición de la matriz y las hipótesis importan: no debe aplicarse sin verificar que el operador cumple la estructura requerida.

El resultado también se comprueba con el residuo y el estado que reporta el algoritmo. Un mensaje de convergencia no sustituye la revisión de la tolerancia y del error relevante.

**Dirección visual**

Representar la cuadrática ½xᵀAx−bᵀx con A=[[2,−1],[−1,2]] y b=(1,0): contornos elípticos y la trayectoria del gradiente conjugado (0,0)→(0.5,0)→(0.667,0.333), que llega a la solución exacta en dos pasos. Después, rótulo con el caso del Cuaderno 09: tridiagonal [−1,2,−1] de orden 100, rtol=10⁻⁸, info=0. Rotularlo como extensión del cuaderno, no como parte central de Tikhonov ni como método universal para cualquier matriz.

**Formulación y datos en pantalla**

A=[[2,−1],[−1,2]] (simétrica definida positiva), b=(1,0): trayectoria (0,0) → (0.5,0) → (0.667,0.333)=A⁻¹b en dos pasos. Cuaderno 09: tridiagonal [−1,2,−1] de orden 100, cg con rtol=10⁻⁸, info=0.

**Qué debe comprenderse**

Que el gradiente conjugado resuelve sistemas simétricos definidos positivos sin formar inversas y que su convergencia se verifica.

**Fidelidad**

Extensión del Cuaderno 09; no es parte central de Tikhonov ni un método para cualquier matriz.

## Escena 8 — Recuperar exige declarar qué estamos suponiendo

**Narración**

En el Cuaderno nueve y en el simulador de regularización explorarás cómo una pequeña dirección singular puede volver inestable una reconstrucción y cómo la regularización cambia el compromiso entre ajuste y estabilidad. En el Laboratorio tres reconstruirás un perfil de temperatura borroso y compararás varias reglas para elegir lambda.

La solución regularizada no es simplemente la solución verdadera. Es la solución que equilibra los datos con una hipótesis explícita. Para confiar en ella debemos decir qué penalizamos, cómo elegimos lambda y qué evidencia permite evaluar el resultado.

Reconstruir no consiste en invertir a ciegas. Consiste en reconocer qué información sobrevivió al proceso de observación y qué parte estamos incorporando como conocimiento previo.

**Dirección visual**

Regresar a los dos modos iniciales. Mostrar el modo débil atenuado, el ruido y la solución regularizada como tres capas distintas. Cerrar con los nombres de las decisiones: operador, penalización, lambda y criterio de selección.

**Formulación y datos en pantalla**

Decisiones: operador A, penalización L, parámetro λ, criterio de selección. simulador_regularizacion.html: controles «Regularización λ» y «Ruido en el dato débil».

**Qué debe comprenderse**

Que una solución regularizada combina datos e hipótesis explícitas.

**Fidelidad**

La exploración se remite al Cuaderno 09, al simulador y al Laboratorio 3, que deconvoluciona un perfil térmico con TSVD y Tikhonov. Solo este ejemplo didáctico conoce x verdadero.

## Notas de fidelidad y límites

- Ejemplo sintético reproducible: `A=diag(1,0.01)`, `x_true=[1,1]`, `η=[0,0.005]`, `b=A x_true+η=[1,0.015]`. Inversión directa: `[1,1.5]`. Este ejemplo es propio del video; el Cuaderno 09 usa el mismo operador con `b=[1,1]`.
- Tikhonov con `L=I` y convención `λ²‖x‖²`: el factor de filtrado es `fᵢ=σᵢ²/(σᵢ²+λ²)` y el coeficiente que reemplaza a `1/σᵢ` es `σᵢ/(σᵢ²+λ²)`. Para λ=0.005, `f₂=0.8` y `xλ≈[0.999975,1.2]`; para λ=0.02, `f₂=0.2` y `xλ≈[0.999600,0.3]`.
- `simulador_regularizacion.html` usa la convención `λ‖x‖²` con `A=diag(1,0.08)`; sirve para explorar el compromiso, no para reproducir las cifras del guion.
- Residuo y error frente a la solución verdadera se muestran solo porque este ejemplo didáctico conoce `x_true`.
- Curva L editorial reproducible (no salida del Cuaderno 09): `λ=logspace(-4,0,9)`, datos en `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/curva_l.csv`, generados por `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/generar_curva_l.py`. Con este operador cuadrado e invertible no hay rama vertical: la curva es un escalón con máxima curvatura cerca de λ≈0.037.
- Gradiente conjugado: extensión del Cuaderno 09 para matrices simétricas definidas positivas; `info`, tolerancia y residuo se muestran explícitamente.
- El Laboratorio 3 compara TSVD, Tikhonov, curva L y principio de discrepancia en una deconvolución; la narración solo lo anuncia en el cierre.

### Duración orientativa

La narración suma 926 palabras: 6,39 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
