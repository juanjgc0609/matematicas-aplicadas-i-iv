# Conceptos visuales — V022 — Dos pendientes no son lo mismo que una buena predicción

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — Una trayectoria exacta como referencia
- **Ancla de voz:** Tomemos una variable que decae según una ley proporcional a su estado: ye prima es menos diez por ye, y comienza en uno.
- **Entrada de la acción visual:** «construye la trayectoria paso a paso»
- **Idea visual:** Un punto parte de y=1 y sigue la curva exponencial hasta t=0.5. Congelar el valor exacto al final y mostrar una regla temporal con solo cinco pasos de h=0.1. No introducir método todavía. Pregunta en pantalla: «¿qué ocurre si solo miramos la pendiente al comienzo de cada paso?»
- **Inferencia matemática:** El método numérico construye una trayectoria a partir de información local en pasos finitos.
- **Datos/fórmulas:** y′=−10y, y(0)=1, 0≤t≤0.5; y(0.5)=e⁻⁵≈0.006737947.

## S02 — Heun mira el comienzo y el final previsto
- **Ancla de voz:** Euler, que ya conoces, utiliza la pendiente al comienzo del paso.
- **Entrada de la acción visual:** «primero hace una predicción con»
- **Idea visual:** Dibujar un paso h desde (t_n,y_n). La pendiente k1 genera un punto predictor al final; allí aparece k2. Trazar la recta de predicción y después el segmento corregido con la pendiente promedio. Escribir las fórmulas en dos capas, primero el predictor y luego el corrector; sombrear el trapecio bajo las dos pendientes para ilustrar la regla del trapecio.
- **Inferencia matemática:** Heun utiliza dos evaluaciones de la pendiente y una corrección basada en su promedio.
- **Datos/fórmulas:** k1=f(tn,yn); y*=yn+h k1; k2=f(tn+h,y*); yn+1=yn+h(k1+k2)/2.

## S03 — RK4 toma cuatro muestras dentro del mismo paso
- **Ancla de voz:** El método de Runge-Kutta de cuarto orden, que abreviaremos erre ka cuatro, utiliza cuatro pendientes: al inicio, dos estimaciones en el punto medio y una al final.
- **Entrada de la acción visual:** «Combina la primera y la última»
- **Idea visual:** El paso se representa como un arco de trayectoria. Cuatro marcadores se colocan en el inicio, dos veces en el punto medio (con estados intermedios distintos) y al final. Cada vector de pendiente tiene un peso visual (1, 2, 2, 1). La combinación ponderada produce un único desplazamiento final; no dibujar cuatro trayectorias independientes.
- **Inferencia matemática:** RK4 combina cuatro pendientes ponderadas para obtener una aproximación de orden global cuatro en problemas suaves.
- **Datos/fórmulas:** k1,k2,k3,k4; yn+1=yn+h(k1+2k2+2k3+k4)/6.

## S04 — En el mismo problema, los errores son distintos
- **Ancla de voz:** Con cinco pasos en medio segundo, Heun termina exactamente en un treinta y dosavo, unas cuatro coma seis veces el valor exacto.
- **Entrada de la acción visual:** «Heun termina exactamente en un treinta»
- **Idea visual:** Mostrar tres curvas en la misma escala y un acercamiento al extremo final. Anotar solo los valores finales, con igual número de cifras significativas. El punto de RK4 queda junto a la referencia; Heun queda visible por encima. Mantener la misma h=0.1 y n=5 para ambos. Mostrar el factor por paso: Heun multiplica por 0.5 y RK4 por 0.375 en cada paso (z=hλ=−1).
- **Inferencia matemática:** La comparación justa usa la misma ecuación, intervalo, condición inicial y paso.
- **Datos/fórmulas:** n=5, h=0.1; Heun=0.03125=1/32=0.5⁵; RK4≈0.007416=0.375⁵; exacta≈0.006738; Heun/exacta≈4.64; error relativo RK4≈10 %.

## S05 — Reducir el paso revela el orden
- **Ancla de voz:** Ahora duplicamos el número de pasos y volvemos a hacerlo.
- **Entrada de la acción visual:** «tiende a reducirse aproximadamente por cuatro»
- **Idea visual:** Animar las mallas n=5, 10, 20, 40, 80; debajo, dos curvas log-log de error frente a h. Superponer pendientes guía de 2 y 4, sin afirmar que las primeras muestras deban caer exactamente sobre la recta. Mostrar la tabla abreviada de errores finales por n y los cocientes al duplicar n.
- **Inferencia matemática:** El orden global se observa en la tasa con que disminuye el error al refinar el paso.
- **Datos/fórmulas:** Heun errores: 0.0245121, 0.0023570, 0.0004367, 0.00009706, 0.00002303; RK4: 6.778e−4, 2.673e−5, 1.352e−6, 7.608e−8, 4.513e−9 para n=5,10,20,40,80. Cocientes Heun: 10.40, 5.40, 4.50, 4.22; RK4: 25.36, 19.77, 17.77, 16.86.

## S06 — Error local y global no son la misma cantidad
- **Ancla de voz:** El error local pregunta qué tan lejos queda un paso si comenzamos desde el valor exacto.
- **Entrada de la acción visual:** «El error global acumula los efectos»
- **Idea visual:** Una sola etapa exacta se separa del recorrido acumulado. En el panel superior, un error local por paso; en el inferior, la suma de errores que llega al punto final. Etiquetar O(h³) local y O(h²) global para Heun, y O(h⁵) y O(h⁴) para RK4. Mostrar el conteo de pasos 1/h que explica la pérdida de una potencia. No presentarlo como igualdad exacta de constantes.
- **Inferencia matemática:** La acumulación de errores explica la diferencia entre el orden del error local y el del error global.
- **Datos/fórmulas:** Heun: error local O(h³), global O(h²); RK4: local O(h⁵), global O(h⁴); número de pasos ∝ 1/h; bajo suavidad.

## S07 — A veces conviene dejar que el método elija el paso
- **Ancla de voz:** Un paso muy pequeño puede ser costoso; uno muy grande puede perder cambios importantes.
- **Entrada de la acción visual:** «ajustan el tamaño del paso según»
- **Idea visual:** Mostrar una malla densa en una zona de cambio rápido y una malla más abierta donde la curva es suave, con el ejemplo del Cuaderno 05 (y′=−2y+sin 3t, y(0)=1). Aparece un evento como línea horizontal y=0.5 y el punto donde la trayectoria lo cruza (t≈0.855). Panel lateral con rtol=1e−7 y atol=1e−9; no presentar esos valores como error global certificado.
- **Inferencia matemática:** El control adaptativo distribuye el esfuerzo de cómputo donde el estimador local lo necesita.
- **Datos/fórmulas:** Cuaderno 05: solve_ivp con rtol=1e−7, atol=1e−9 y evento y=0.5 (t≈0.855, celda -008); Entrega 4 para eventos; no prometer cota global automática.

## S08 — Elegir un método es justificar una decisión
- **Ancla de voz:** En el Cuaderno cinco y en la Entrega dos compararás métodos con una misma ecuación y observarás cómo cambia el error al refinar el paso.
- **Entrada de la acción visual:** «La decisión no se reduce a»
- **Idea visual:** Volver a las dos curvas del comienzo. Presentar una ficha de decisión con precisión, costo (evaluaciones de f: Heun 2 por paso, RK4 4 por paso), regularidad y eventos. Mostrar brevemente el simulador de Heun y RK4 con k=2 y n=6. Cerrar sobre una trayectoria y la pregunta: «¿qué evidencia te haría reducir el paso?»
- **Inferencia matemática:** La selección del integrador debe justificarse por error, costo y características del problema.
- **Datos/fórmulas:** RA2; Cuaderno 05; Entrega 2 (y′=t−y, h=0.2, 0.1, 0.05; tolerancia 10⁻⁵); simulador_heun_rk4.html con k=2, n=6.
