# Conceptos visuales — V027 — Ajustar parámetros no significa descubrir la verdad

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — Tenemos trayectorias, pero no conocemos sus parámetros
- **Ancla de voz:** Dos compartimentos intercambian una sustancia.
- **Entrada de la acción visual:** «pero no conocemos las dos tasas»
- **Idea visual:** Dibujar dos compartimentos conectados por un flujo; una flecha sale de x1 hacia x2 y otra representa la pérdida desde x2. Aparecen, uno a uno, puntos de observación de ambos estados en t entre 0 y 10. Cerrar con la pregunta en pantalla: «¿podemos recuperar las tasas a partir de estas curvas?».
- **Inferencia matemática:** La calibración invierte el problema: las observaciones se conocen y los parámetros del modelo son desconocidos.
- **Datos/fórmulas:** x1′=−k12 x1; x2′=k12 x1−k2 x2; X(0)=(1,0).

## S02 — Primero construimos el modelo dinámico
- **Ancla de voz:** El primer compartimento sigue una caída exponencial porque pierde material a una tasa proporcional a su cantidad.
- **Entrada de la acción visual:** «Las constantes k uno dos»
- **Idea visual:** Mostrar el sistema y resaltar dónde aparece cada parámetro: k12 en las dos ecuaciones y k2 solo en la segunda. Trazar x1(t) y x2(t) en paneles distintos, generadas integrando el modelo con los valores del experimento sintético; esos valores se muestran en un recuadro que se revela al final de la escena. Pausa de predicción de unos 2 s tras la pregunta sobre la pérdida del segundo compartimento.
- **Inferencia matemática:** Los parámetros deben estar conectados con mecanismos distintos y con estados realmente observados.
- **Datos/fórmulas:** k12=0.45, k2=0.18 (valores generadores del experimento sintético; no son mediciones reales).

## S03 — El optimizador compara observaciones y predicciones
- **Ancla de voz:** Para cada par de parámetros, resolvemos el sistema y obtenemos una trayectoria predicha.
- **Entrada de la acción visual:** «la diferencia es un residuo»
- **Idea visual:** Mostrar un punto observado y la predicción del modelo; aparece un segmento residual vertical. Repetir en cada tiempo y en ambos compartimentos. Apilar los residuos como un vector columna. Después mostrar las curvas de nivel del costo en el plano (k12, k2), con k12 de 0.3 a 0.6 y k2 de 0.1 a 0.3, y marcar el mínimo; rotular que ese plano es el espacio de parámetros, no el de estados.
- **Inferencia matemática:** La calibración minimiza una función de residuos; el mínimo numérico no demuestra que los parámetros sean únicos o identificables.
- **Datos/fórmulas:** r_i(θ)=x_model(t_i;θ)−x_i^obs; mínimo de ½‖r(θ)‖² sobre θ=(k12, k2).

## S04 — La sensibilidad está en el Jacobiano de residuos
- **Ancla de voz:** El Jacobiano describe cuánto cambia cada residuo cuando modificamos cada parámetro.
- **Entrada de la acción visual:** «Si ambas columnas apuntan casi»
- **Idea visual:** En el espacio de residuos, mostrar las dos columnas del Jacobiano como flechas. Primero separadas; después, en un ejemplo ilustrativo rotulado como tal, casi paralelas. Animar una perturbación pequeña de k12 y otra de k2 y comparar cómo se mueven las predicciones. Presentar la descomposición en valores singulares del Jacobiano solo como diagnóstico geométrico local.
- **Inferencia matemática:** La identificabilidad local depende de si los datos distinguen las direcciones de cambio de los parámetros.
- **Datos/fórmulas:** J_r(θ)=∂r/∂θ; J_r=UΣVᵀ; las columnas de V dan las combinaciones de parámetros.

## S05 — Un parámetro puede ser invisible si no observamos el estado adecuado
- **Ancla de voz:** En este modelo hay una prueba clara.
- **Entrada de la acción visual:** «cambiarlo no modifica la trayectoria observada»
- **Idea visual:** Congelar x1(t) y cambiar k2 varias veces: la curva de x1 no se mueve y la de x2 sí. En la matriz de sensibilidad, la columna de k2 restringida a las observaciones de x1 queda en cero.
- **Inferencia matemática:** La identificabilidad exige que el parámetro afecte a las observaciones disponibles de manera distinguible.
- **Datos/fórmulas:** Observando solo x1(t): ∂x1/∂k2=0, de modo que k2 no se identifica a partir de x1.

## S06 — La validación pregunta qué ocurre con datos que no ajustamos
- **Ancla de voz:** El cuaderno genera cincuenta y un instantes de medición entre cero y diez, añade ruido reproducible a ambos estados y reserva una de cada cinco observaciones para validación.
- **Entrada de la acción visual:** «reserva una de cada cinco observaciones»
- **Idea visual:** Mostrar los 51 tiempos en [0,10] con la máscara de validación «índice múltiplo de 5» (11 puntos de validación, incluido t=0; 40 de entrenamiento). Mostrar los puntos de entrenamiento, los de validación con otro marcador y las dos trayectorias ajustadas. Separar los residuos por estado. No llamar a esta validación «extrapolación futura»: los puntos están intercalados en el intervalo.
- **Inferencia matemática:** Una partición reservada evalúa el ajuste fuera de los datos usados para calibrar, pero aquí no es una prueba temporal futura.
- **Datos/fórmulas:** θ generador=(0,45; 0,18); θ̂≈(0,45165; 0,17907); RMSE de entrenamiento≈0,00802; RMSE de validación≈0,00874; amplitud del error de medición 0,008.

## S07 — Un ajuste pequeño todavía necesita diagnóstico
- **Ancla de voz:** El Jacobiano del ajuste tiene dos valores singulares, ocho coma nueve y tres coma nueve.
- **Entrada de la acción visual:** «el menor caería más de diez veces»
- **Idea visual:** Dos pares de barras con los valores singulares (8,98 y 3,93 con el horizonte completo; 1,76 y 0,32 hasta t=1,5). Luego, con las mediciones de la sangre, el modelo de dos compartimentos y la alternativa x₂=A·t·e^{−kt} superpuestos, y debajo sus residuos en el tiempo.
- **Inferencia matemática:** La calibración debe acompañarse de sensibilidad, diagnóstico de residuos y comparación de modelos con datos reservados.
- **Datos/fórmulas:** condición≈2,28; validación en sangre 0,0073 frente a 0,0093; correlación de residuos consecutivos −0,12 frente a +0,18.

## S08 — Calibrar es contrastar el modelo con evidencia nueva
- **Ancla de voz:** En el Cuaderno doce y en la Entrega siete calibrarás modelos dinámicos y reservarás datos para comprobarlos.
- **Entrada de la acción visual:** «Un optimizador encuentra una solución»
- **Idea visual:** Cerrar con la secuencia modelo → parámetros → simulación → residuos → Jacobiano → validación. La última imagen muestra la curva predicha y los puntos reservados, con la pregunta «¿qué evidencia faltaría para confiar?». Si se muestra el simulador de calibración, rotularlo como otro modelo (logístico) validado por extrapolación.
- **Inferencia matemática:** La confianza en un modelo requiere estructura, identificabilidad, validación y diagnóstico de residuos.
- **Datos/fórmulas:** RA6; Cuaderno 12; Entrega 7; simulador_calibracion_dinamica.html (modelo logístico).
