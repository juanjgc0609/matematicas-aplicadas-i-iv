# Conceptos visuales — V024 — Cuando el método numérico impone un paso imposible

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — Una solución lenta puede esconder un modo rapidísimo
- **Ancla de voz:** Consideremos una ecuación cuya solución exacta es el coseno del tiempo menos una exponencial que desaparece casi de inmediato.
- **Entrada de la acción visual:** «Aunque ese transitorio desaparezca enseguida»
- **Idea visual:** Mostrar la curva exacta cos(t)−exp(−1000t) en una vista global (t de 0 a 1) y luego un acercamiento a t≈0 (t de 0 a 0.01). El término exponencial rápido aparece como una capa inicial que desaparece en milésimas de unidad de tiempo. Mantener en pantalla la curva lenta cos(t) como referencia.
- **Inferencia matemática:** La rigidez aparece cuando coexisten escalas temporales muy distintas y la estabilidad numérica restringe el paso.
- **Datos/fórmulas:** y′=−1000(y−cos t)−sin t, y(0)=0; y(t)=cos t−e^(−1000t).

## S02 — Dos escalas temporales compiten
- **Ancla de voz:** El modo rápido tiene una escala temporal aproximada de una milésima; el movimiento lento cambia en una escala del orden de uno.
- **Entrada de la acción visual:** «un método explícito puede estar obligado»
- **Idea visual:** Colocar dos relojes: uno marca 0.001 y otro 1. Mostrar una ampliación temporal. Después, una malla uniforme basada en la escala lenta (h=0.1) y una malla que cumple la restricción rápida (h<0.002). El contraste visual debe ser cuantitativo, no un adjetivo «rápido» o «lento» sin escala.
- **Inferencia matemática:** La rigidez no es simplemente que una solución cambie rápido; es la coexistencia de escalas y restricciones de estabilidad.
- **Datos/fórmulas:** τ_fast≈1/1000=0.001; τ_slow≈1; malla lenta h=0.1 frente a h<0.002.

## S03 — La estabilidad se estudia con una ecuación de prueba
- **Ancla de voz:** Para estudiar qué hace un método con una exponencial, usamos la ecuación de prueba ye prima igual a lambda por ye.
- **Entrada de la acción visual:** «un factor de amplificación erre de»
- **Idea visual:** Una barra de amplitud se actualiza por un factor R(hλ). Si |R|<1 la barra disminuye; si |R|>1 crece. Comparar en cada paso el factor exacto e^{hλ} con R(hλ). Separar la curva exacta de la sucesión numérica. Introducir z=hλ como variable adimensional.
- **Inferencia matemática:** La estabilidad absoluta analiza el comportamiento del factor de amplificación del método sobre la ecuación de prueba.
- **Datos/fórmulas:** y′=λy; z=hλ; exacto: y(t+h)=e^{z}y(t); método: y_{n+1}=R(z)y_n.

## S04 — Euler explícito tiene una región limitada
- **Ancla de voz:** Para Euler explícito, el factor es uno más hache por lambda.
- **Entrada de la acción visual:** «el paso debe ser menor que»
- **Idea visual:** Dibujar |1+z| sobre el eje real negativo z=hλ y sombrear el intervalo estable −2<z<0. Luego marcar z=−1000h sobre el eje: al aumentar h, el punto sale de la región. En el tiempo, mostrar un paso pequeño (h=0.001, R=0) y otro que alterna y crece (h=0.01, R=−9).
- **Inferencia matemática:** La restricción de estabilidad explícita fuerza h<0.002 para λ=−1000 en Euler.
- **Datos/fórmulas:** R(z)=1+z; −2<hλ<0; λ=−1000 ⇒ 0<h<0.002; h=0.01 ⇒ R=−9; h=0.001 ⇒ R=0.

## S05 — Los métodos implícitos cambian la región de estabilidad
- **Ancla de voz:** Los métodos implícitos calculan el nuevo estado a partir de una relación que también depende de ese estado.
- **Entrada de la acción visual:** «métodos como Radau dos A»
- **Idea visual:** Mostrar RK45, Radau y BDF sobre la misma solución exacta en [0,1]. Al lado, contadores de pasos, evaluaciones, Jacobianos y factorizaciones LU con los valores del Cuaderno 11. No destacar un método como ganador universal; la tabla se recalcula al ejecutar el cuaderno con tolerancias declaradas.
- **Inferencia matemática:** Los integradores implícitos intercambian costo algebraico por mejores propiedades de estabilidad para problemas rígidos.
- **Datos/fórmulas:** Cuaderno 11, rtol=1e−6, atol=1e−8, SciPy 1.18.1: RK45 378 pasos, 2270 evaluaciones; Radau 54 pasos, 398 evaluaciones, 3 Jacobianos, 46 LU; BDF 113 pasos, 240 evaluaciones, 4 Jacobianos, 28 LU.

## S06 — A-estabilidad y L-estabilidad responden preguntas distintas
- **Ancla de voz:** Un método es A estable si su región de estabilidad contiene todo el semiplano izquierdo.
- **Entrada de la acción visual:** «la regla del trapecio es A»
- **Idea visual:** Mostrar el plano complejo y dos regiones: una contiene todo el semiplano izquierdo; otra, además, lleva los puntos muy a la izquierda hacia amplificación cercana a cero. Etiquetar A-estabilidad y L-estabilidad. Comparar Euler implícito (R→0) con el trapecio (R→−1) sobre el eje real negativo. Aclarar que no todos los métodos implícitos tienen estas propiedades.
- **Inferencia matemática:** A-estabilidad y L-estabilidad son propiedades diferentes de la función de estabilidad del integrador.
- **Datos/fórmulas:** |R(z)|≤1 para Re(z)≤0; L-estabilidad añade R(z)→0 cuando z→−∞. Euler implícito R=1/(1−z)→0; trapecio R=(1+z/2)/(1−z/2)→−1.

## S07 — La rigidez también aparece al discretizar el espacio
- **Ancla de voz:** Una ecuación de difusión en el espacio puede transformarse en un gran sistema de ecuaciones diferenciales al discretizar la variable espacial.
- **Entrada de la acción visual:** «aparecen autovalores negativos cuya magnitud»
- **Idea visual:** Mostrar una barra de difusión sobre una malla gruesa y otra refinada (N=10 y N=80 nodos interiores). Al refinar Δx, aparecen modos espaciales con tasas más negativas: λ_min≈−474 y λ_min≈−26 234, mientras el autovalor de menor magnitud se acerca a −π²≈−9.87. Visualizar la escala de autovalores creciendo como Δx⁻². Rotular este bloque como extensión del método de líneas del Cuaderno 11, no como objetivo central.
- **Inferencia matemática:** El método de líneas convierte la difusión en un sistema rígido cuya escala temporal depende de la malla espacial.
- **Datos/fórmulas:** u_t=u_xx en [0,1], Dirichlet; λ_j=−(4/Δx²)sin²(jπΔx/2); max|λ_j|≈4/Δx²; Euler explícito exige h≤Δx²/2.

## S08 — Elegir el integrador exige mirar el problema y el error
- **Ancla de voz:** En el Cuaderno once compararás un método explícito y dos métodos rígidos con tolerancias declaradas, y en la Entrega seis contrastarás Euler explícito e implícito con dos pasos distintos.
- **Entrada de la acción visual:** «El número de pasos no»
- **Idea visual:** Cerrar con una matriz de decisión: «escalas», «estabilidad», «error», «costo». El sistema rígido vuelve a aparecer con sus tres trayectorias y una tabla donde se reportan las métricas del entorno, sin convertir un conteo particular en ley general. Inserto breve del simulador de rigidez rotulado «análogo de dos escalas (λ entre 3 y 80)».
- **Inferencia matemática:** La elección del integrador es una decisión basada en estabilidad, precisión, costo y objetivo del modelo.
- **Datos/fórmulas:** RA3; Cuaderno 11; Entrega 6 (Euler explícito e implícito, h=0.01 y 0.001); simulador_rigidez.html (u′=−u, v′=−λv).
