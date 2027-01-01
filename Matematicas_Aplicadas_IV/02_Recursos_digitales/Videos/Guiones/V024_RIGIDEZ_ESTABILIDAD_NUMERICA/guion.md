# V024 — Cuando el método numérico impone un paso imposible

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U2  
**ID curricular:** `VID-MAIV-U2-02`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 8 — Estabilidad numérica y rigidez en sistemas lineales (estabilidad absoluta, A-estabilidad, L-estabilidad y rigidez al discretizar)  
**Laboratorio:** Laboratorio 2 — Sistemas lineales, estabilidad y rigidez  
**Entregas:** Entrega 4 — Oscilaciones, estabilidad numérica y rigidez  
**Simuladores:** `simulador_rigidez.html`; `simulador_estabilidad_sistemas.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 672 palabras; 4,63 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Por qué un integrador puede necesitar cientos de pasos y miles de evaluaciones para seguir una solución que, a simple vista, parece cambiar lentamente?

## Propósito didáctico

Explicar escalas temporales, estabilidad absoluta, región de estabilidad de Euler explícito, rigidez y criterios para elegir métodos implícitos Radau o BDF, separando estabilidad de precisión.

## Escena 1 — Una solución lenta puede esconder un modo rapidísimo

**Narración**

Consideremos una ecuación cuya solución exacta es el coseno del tiempo menos una exponencial que desaparece casi de inmediato. Después del instante inicial, la curva parece seguir tranquilamente al coseno. Sin embargo, al principio contiene un transitorio muy rápido. Aunque ese transitorio desaparezca enseguida, un método explícito lo sigue sintiendo durante toda la integración y puede volverse inestable si el paso no es suficientemente pequeño, incluso cuando la parte visible de la solución cambia despacio.

**Dirección visual**

Mostrar la curva exacta cos(t)−exp(−1000t) en una vista global (t de 0 a 1) y luego un acercamiento a t≈0 (t de 0 a 0.01). El término exponencial rápido aparece como una capa inicial que desaparece en milésimas de unidad de tiempo. Mantener en pantalla la curva lenta cos(t) como referencia.

**Formulación y datos en pantalla**

`y′=−1000(y−cos t)−sin t, y(0)=0; y(t)=cos t−e^(−1000t).`

**Qué debe comprenderse**

La rigidez aparece cuando coexisten escalas temporales muy distintas y la estabilidad numérica restringe el paso.

**Fidelidad**

Problema del Cuaderno 8 y de la Entrega 6. La inestabilidad de un método explícito no depende de resolver el transitorio: el autovalor −1000 está presente en todo el intervalo.

## Escena 2 — Dos escalas temporales compiten

**Narración**

El modo rápido tiene una escala temporal aproximada de una milésima; el movimiento lento cambia en una escala del orden de uno. No necesitamos seguir cada detalle microscópico para describir la parte lenta, pero un método explícito puede estar obligado a utilizar pasos muy pequeños para no amplificar artificialmente el modo rápido. Esa es la tensión de un problema rígido: la estabilidad, no solo la precisión deseada, puede determinar el paso.

**Dirección visual**

Colocar dos relojes: uno marca 0.001 y otro 1. Mostrar una ampliación temporal. Después, una malla uniforme basada en la escala lenta (h=0.1) y una malla que cumple la restricción rápida (h<0.002). El contraste visual debe ser cuantitativo, no un adjetivo «rápido» o «lento» sin escala.

**Formulación y datos en pantalla**

`τ_fast≈1/1000=0.001; τ_slow≈1; malla lenta h=0.1 frente a h<0.002.`

**Qué debe comprenderse**

La rigidez no es simplemente que una solución cambie rápido; es la coexistencia de escalas y restricciones de estabilidad.

**Fidelidad**

Las escalas son órdenes de magnitud (1/|λ| y la escala del coseno), no valores exactos. La cota h<0.002 se justifica en la Escena 4.

## Escena 3 — La estabilidad se estudia con una ecuación de prueba

**Narración**

Para estudiar qué hace un método con una exponencial, usamos la ecuación de prueba ye prima igual a lambda por ye. En cada paso de tamaño hache, la solución exacta se multiplica por e a la hache lambda. Un método numérico produce, en cada paso, un factor de amplificación erre de hache lambda. Si ese factor tiene módulo mayor que uno, el error puede crecer aunque la solución exacta esté decayendo. La región de estabilidad pertenece al método, no al fenómeno físico.

**Dirección visual**

Una barra de amplitud se actualiza por un factor R(hλ). Si |R|<1 la barra disminuye; si |R|>1 crece. Comparar en cada paso el factor exacto e^{hλ} con R(hλ). Separar la curva exacta de la sucesión numérica. Introducir z=hλ como variable adimensional.

**Formulación y datos en pantalla**

`y′=λy; z=hλ; exacto: y(t+h)=e^{z}y(t); método: y_{n+1}=R(z)y_n.`

**Qué debe comprenderse**

La estabilidad absoluta analiza el comportamiento del factor de amplificación del método sobre la ecuación de prueba.

**Fidelidad**

La ecuación de prueba representa la linealización del modo rápido (λ=−1000); el análisis es lineal y local.

## Escena 4 — Euler explícito tiene una región limitada

**Narración**

Para Euler explícito, el factor es uno más hache por lambda. Cuando lambda es negativo y real, la estabilidad exige que ese factor tenga módulo menor que uno. Eso equivale a que el producto de hache por lambda esté entre menos dos y cero. En nuestro modo rápido, lambda es menos mil; por tanto, el paso debe ser menor que dos milésimas. Un paso más grande no solo pierde exactitud: puede hacer crecer una aproximación que debería decaer.

**Dirección visual**

Dibujar |1+z| sobre el eje real negativo z=hλ y sombrear el intervalo estable −2<z<0. Luego marcar z=−1000h sobre el eje: al aumentar h, el punto sale de la región. En el tiempo, mostrar un paso pequeño (h=0.001, R=0) y otro que alterna y crece (h=0.01, R=−9).

**Formulación y datos en pantalla**

`R(z)=1+z; −2<hλ<0; λ=−1000 ⇒ 0<h<0.002; h=0.01 ⇒ R=−9; h=0.001 ⇒ R=0.`

**Qué debe comprenderse**

La restricción de estabilidad explícita fuerza h<0.002 para λ=−1000 en Euler.

**Fidelidad**

El eje es z=hλ real negativo. Los pasos 0.01 y 0.001 son los de la Entrega 6, donde el estudiante compara Euler explícito e implícito.

## Escena 5 — Los métodos implícitos cambian la región de estabilidad

**Narración**

Los métodos implícitos calculan el nuevo estado a partir de una relación que también depende de ese estado. Eso requiere resolver una ecuación algebraica en cada paso, y en sistemas grandes puede exigir un Jacobiano y factorizaciones. A cambio, métodos como Radau dos A o las fórmulas de diferencias hacia atrás, conocidas por su sigla en inglés, be de efe, pueden tener regiones de estabilidad apropiadas para problemas rígidos y permitir pasos mayores. No son gratis ni universalmente superiores: hay que comparar error, costo y estructura del problema.

**Dirección visual**

Mostrar RK45, Radau y BDF sobre la misma solución exacta en [0,1]. Al lado, contadores de pasos, evaluaciones, Jacobianos y factorizaciones LU con los valores del Cuaderno 8. No destacar un método como ganador universal; la tabla se recalcula al ejecutar el cuaderno con tolerancias declaradas.

**Formulación y datos en pantalla**

`Cuaderno 8, rtol=1e−6, atol=1e−8, SciPy 1.18.1: RK45 378 pasos, 2270 evaluaciones; Radau 54 pasos, 398 evaluaciones, 3 Jacobianos, 46 LU; BDF 113 pasos, 240 evaluaciones, 4 Jacobianos, 28 LU.`

**Qué debe comprenderse**

Los integradores implícitos intercambian costo algebraico por mejores propiedades de estabilidad para problemas rígidos.

**Fidelidad**

Los conteos cambian con la versión de SciPy y las tolerancias; se muestran con su versión. RK45 necesita cientos de pasos porque su región de estabilidad real llega a z≈−3.31 (h≲0.0033), no por falta de precisión.

## Escena 6 — A-estabilidad y L-estabilidad responden preguntas distintas

**Narración**

Un método es A estable si su región de estabilidad contiene todo el semiplano izquierdo. La estabilidad L añade que los modos muy rígidos se amortiguan fuertemente cuando hache por lambda se hace muy negativo. Esa diferencia importa cuando la parte rápida ya no es físicamente relevante para el horizonte que queremos estudiar. Euler implícito es A estable y L estable; la regla del trapecio es A estable pero no L estable: su factor tiende a menos uno y los modos rígidos oscilan sin amortiguarse. Radau dos A es L estable; en los métodos be de efe las propiedades dependen del orden, por eso no basta con decir que todo método implícito es estable para cualquier problema.

**Dirección visual**

Mostrar el plano complejo y dos regiones: una contiene todo el semiplano izquierdo; otra, además, lleva los puntos muy a la izquierda hacia amplificación cercana a cero. Etiquetar A-estabilidad y L-estabilidad. Comparar Euler implícito (R→0) con el trapecio (R→−1) sobre el eje real negativo. Aclarar que no todos los métodos implícitos tienen estas propiedades.

**Formulación y datos en pantalla**

`|R(z)|≤1 para Re(z)≤0; L-estabilidad añade R(z)→0 cuando z→−∞. Euler implícito R=1/(1−z)→0; trapecio R=(1+z/2)/(1−z/2)→−1.`

**Qué debe comprenderse**

A-estabilidad y L-estabilidad son propiedades diferentes de la función de estabilidad del integrador.

**Fidelidad**

Los límites de R(z) se verificaron simbólicamente. BDF de orden 1 y 2 son A estables; los órdenes superiores no lo son, aunque tienen regiones amplias. La Entrega 6 compara Euler explícito e implícito.

## Escena 7 — La rigidez también aparece al discretizar el espacio

**Narración**

Una ecuación de difusión en el espacio puede transformarse en un gran sistema de ecuaciones diferenciales al discretizar la variable espacial. Al refinar la malla, aparecen autovalores negativos cuya magnitud crece aproximadamente como uno sobre el paso espacial al cuadrado. Así, una malla más fina mejora la resolución espacial, pero puede endurecer la restricción de estabilidad temporal. Es una conexión entre discretización, espectro y elección del integrador.

**Dirección visual**

Mostrar una barra de difusión sobre una malla gruesa y otra refinada (N=10 y N=80 nodos interiores). Al refinar Δx, aparecen modos espaciales con tasas más negativas: λ_min≈−474 y λ_min≈−26 234, mientras el autovalor de menor magnitud se acerca a −π²≈−9.87. Visualizar la escala de autovalores creciendo como Δx⁻². Rotular este bloque como extensión del método de líneas del Cuaderno 8, no como objetivo central.

**Formulación y datos en pantalla**

`u_t=u_xx en [0,1], Dirichlet; λ_j=−(4/Δx²)sin²(jπΔx/2); max|λ_j|≈4/Δx²; Euler explícito exige h≤Δx²/2.`

**Qué debe comprenderse**

El método de líneas convierte la difusión en un sistema rígido cuya escala temporal depende de la malla espacial.

**Fidelidad**

La cota h≤Δx²/2 es la de Euler explícito sobre el eje real; el Cuaderno 8 (sección 4) calcula los autovalores con N=10 y N=80 y compara Euler explícito, Euler implícito y Crank–Nicolson con N=80. Es una extensión, no el objetivo central del episodio.

## Escena 8 — Elegir el integrador exige mirar el problema y el error

**Narración**

En el Cuaderno ocho compararás un método explícito y dos métodos rígidos con tolerancias declaradas, y en la Entrega seis contrastarás Euler explícito e implícito con dos pasos distintos. En el Laboratorio dos contarás pasos y evaluaciones de varios integradores en un problema químico rígido. El número de pasos no es el error; el número de evaluaciones no es la precisión; y una solución que parece suave puede ocultar una dinámica rápida. La decisión debe combinar estabilidad, error medido, tolerancias, costo y el horizonte físico de interés. Solo entonces tiene sentido cambiar de integrador.

**Dirección visual**

Cerrar con una matriz de decisión: «escalas», «estabilidad», «error», «costo». El sistema rígido vuelve a aparecer con sus tres trayectorias y una tabla donde se reportan las métricas del entorno, sin convertir un conteo particular en ley general. Inserto breve del simulador de rigidez rotulado «análogo de dos escalas (λ entre 3 y 80)».

**Formulación y datos en pantalla**

`RA3; Cuaderno 8; Entrega 6 (Euler explícito e implícito, h=0.01 y 0.001); simulador_rigidez.html (u′=−u, v′=−λv).`

**Qué debe comprenderse**

La elección del integrador es una decisión basada en estabilidad, precisión, costo y objetivo del modelo.

**Fidelidad**

El Laboratorio 2 compara RK45, Radau, BDF y LSODA en el problema de Robertson, no en el del video; el cierre remite al Cuaderno 8, a la Entrega 6 y al laboratorio. El simulador usa u′=−u, v′=−λv con λ entre 3 y 80 y solo Euler explícito e implícito: es un análogo, no el problema con λ=−1000.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. El problema rígido es el mismo del Cuaderno 8 y de la Entrega 6; los conteos de integradores se reportan con la versión de SciPy usada.

### Materiales y simuladores

El cierre remite al Cuaderno 8, a la Entrega 6 y al Laboratorio 2 (rigidez en el problema de Robertson). `simulador_rigidez.html` es un análogo de dos escalas (u′=−u, v′=−λv, λ entre 3 y 80, h entre 0.005 y 0.25) con Euler explícito e implícito; no reproduce λ=−1000, el término cos t ni RK45, Radau o BDF.

### Notas de locución

«Radau IIA» se lee «Radau dos A»; «BDF» se glosa en su primera mención y luego se pronuncia «be de efe». «A estable» y «estabilidad L» se escriben sin guion para evitar pausas del motor de voz.

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 75 | 31 | 0:00 |
| 2 | 71 | 29 | 0:31 |
| 3 | 82 | 34 | 1:00 |
| 4 | 78 | 32 | 1:34 |
| 5 | 88 | 36 | 2:07 |
| 6 | 117 | 48 | 2:43 |
| 7 | 67 | 28 | 3:31 |
| 8 | 78 | 32 | 3:59 |
| Total | 656 | 271 | |
