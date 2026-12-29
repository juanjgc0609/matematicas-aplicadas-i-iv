# V027 — Ajustar parámetros no significa descubrir la verdad

**Curso:** Matemáticas Aplicadas IV  
**Unidad:** U3  
**ID curricular:** `VID-MAIV-U3-03`  
**Resultado de aprendizaje:** RA6  
**Cuadernos:** Cuaderno 12 (calibración de dos compartimentos, Jacobiano de residuos, identificabilidad, incertidumbre y validación)  
**Laboratorio:** Laboratorio 3 — Equilibrios no lineales y calibración  
**Entregas:** Entrega 7 — Calibración, validación e identificabilidad dinámica; proyecto integrado del curso  
**Simuladores:** `simulador_calibracion_dinamica.html`  
**Estado:** guion en revisión de narración; sin voz, animación ni render.  
**Locución estimada:** 613 palabras; 4,23 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Si dos parámetros pueden producir trayectorias parecidas, ¿cómo sabemos si los datos realmente permiten distinguirlos?

## Propósito didáctico

Construir la calibración dinámica como problema inverso y explicar residuos, mínimos cuadrados no lineales, Jacobiano de sensibilidad, identificabilidad, partición de entrenamiento y validación e incertidumbre, sin presentar el optimizador como garantía de verdad.

## Escena 1 — Tenemos trayectorias, pero no conocemos sus parámetros

**Narración**

Dos compartimentos intercambian una sustancia. En el primero, la cantidad disminuye porque transfiere parte al segundo. En el segundo, la cantidad aumenta por esa transferencia y disminuye por una pérdida propia. Podemos medir ambas cantidades a lo largo del tiempo, pero no conocemos las dos tasas que controlan el proceso. El problema ya no es simular hacia adelante: es reconstruir parámetros a partir de observaciones.

**Dirección visual**

Dibujar dos compartimentos conectados por un flujo; una flecha sale de x1 hacia x2 y otra representa la pérdida desde x2. Aparecen, uno a uno, puntos de observación de ambos estados en t entre 0 y 10. Cerrar con la pregunta en pantalla: «¿podemos recuperar las tasas a partir de estas curvas?».

**Formulación y datos en pantalla**

`x1′=−k12 x1; x2′=k12 x1−k2 x2; X(0)=(1,0).`

**Qué debe comprenderse**

La calibración invierte el problema: las observaciones se conocen y los parámetros del modelo son desconocidos.

**Fidelidad**

Modelo y condición inicial del Cuaderno 12. Los datos son sintéticos y se rotulan así en pantalla.

## Escena 2 — Primero construimos el modelo dinámico

**Narración**

El primer compartimento sigue una caída exponencial porque pierde material a una tasa proporcional a su cantidad. El segundo recibe esa transferencia y a la vez pierde material a su propia tasa. Las constantes k uno dos y k dos no son números decorativos: representan mecanismos distintos. Si una medición observa solo el primer compartimento, ¿qué información podría darnos sobre la pérdida del segundo? Todavía no ajustemos nada; primero veamos qué parámetros aparecen en cada ecuación.

**Dirección visual**

Mostrar el sistema y resaltar dónde aparece cada parámetro: k12 en las dos ecuaciones y k2 solo en la segunda. Trazar x1(t) y x2(t) en paneles distintos, generadas integrando el modelo con los valores del experimento sintético; esos valores se muestran en un recuadro que se revela al final de la escena. Pausa de predicción de unos 2 s tras la pregunta sobre la pérdida del segundo compartimento.

**Formulación y datos en pantalla**

`k12=0.45, k2=0.18 (valores generadores del experimento sintético; no son mediciones reales).`

**Qué debe comprenderse**

Los parámetros deben estar conectados con mecanismos distintos y con estados realmente observados.

**Fidelidad**

Valores generadores del Cuaderno 12. Las curvas se integran numéricamente; no se dibujan a mano.

## Escena 3 — El optimizador compara observaciones y predicciones

**Narración**

Para cada par de parámetros, resolvemos el sistema y obtenemos una trayectoria predicha. En cada instante comparamos esa predicción con los datos observados; la diferencia es un residuo. Juntamos todos los residuos de ambos estados en un vector y buscamos los parámetros que minimizan la suma de sus cuadrados. Como el modelo depende de los parámetros de forma no lineal, usamos mínimos cuadrados no lineales.

**Dirección visual**

Mostrar un punto observado y la predicción del modelo; aparece un segmento residual vertical. Repetir en cada tiempo y en ambos compartimentos. Apilar los residuos como un vector columna. Después mostrar las curvas de nivel del costo en el plano (k12, k2), con k12 de 0.3 a 0.6 y k2 de 0.1 a 0.3, y marcar el mínimo; rotular que ese plano es el espacio de parámetros, no el de estados.

**Formulación y datos en pantalla**

`r_i(θ)=x_model(t_i;θ)−x_i^obs; mínimo de ½‖r(θ)‖² sobre θ=(k12, k2).`

**Qué debe comprenderse**

La calibración minimiza una función de residuos; el mínimo numérico no demuestra que los parámetros sean únicos o identificables.

**Fidelidad**

El Cuaderno 12 usa least_squares de SciPy sobre los residuos apilados de x1 y x2. El costo se dibuja a partir de una malla evaluada con el mismo modelo.

## Escena 4 — La sensibilidad está en el Jacobiano de residuos

**Narración**

El Jacobiano describe cuánto cambia cada residuo cuando modificamos cada parámetro. Una columna corresponde a la sensibilidad frente a k uno dos; otra, frente a k dos. Si ambas columnas apuntan casi en la misma dirección, cambios distintos de parámetros pueden producir efectos parecidos en los datos. Los valores singulares del Jacobiano, junto con sus vectores singulares, muestran qué combinaciones de parámetros quedan bien determinadas y cuáles son difíciles de distinguir.

**Dirección visual**

En el espacio de residuos, mostrar las dos columnas del Jacobiano como flechas. Primero separadas; después, en un ejemplo ilustrativo rotulado como tal, casi paralelas. Animar una perturbación pequeña de k12 y otra de k2 y comparar cómo se mueven las predicciones. Presentar la descomposición en valores singulares del Jacobiano solo como diagnóstico geométrico local.

**Formulación y datos en pantalla**

`J_r(θ)=∂r/∂θ; J_r=UΣVᵀ; las columnas de V dan las combinaciones de parámetros.`

**Qué debe comprenderse**

La identificabilidad local depende de si los datos distinguen las direcciones de cambio de los parámetros.

**Fidelidad**

Los valores singulares dependen de la escala de los parámetros y de los datos; no son un índice universal de incertidumbre.

## Escena 5 — Un parámetro puede ser invisible si no observamos el estado adecuado

**Narración**

En este modelo hay una prueba clara. La ecuación del primer compartimento depende de k uno dos, pero no de k dos. Si solo medimos el primer compartimento, ningún ajuste podrá recuperar k dos a partir de esos datos: cambiarlo no modifica la trayectoria observada. El optimizador podría devolver un número, pero ese número no estaría determinado por la evidencia. Observar también el segundo compartimento aporta la información que falta.

**Dirección visual**

Congelar x1(t) y cambiar k2 varias veces: la curva de x1 no se mueve y la de x2 sí. En la matriz de sensibilidad, la columna de k2 restringida a las observaciones de x1 queda en cero.

**Formulación y datos en pantalla**

`Observando solo x1(t): ∂x1/∂k2=0, de modo que k2 no se identifica a partir de x1.`

**Qué debe comprenderse**

La identificabilidad exige que el parámetro afecte a las observaciones disponibles de manera distinguible.

**Fidelidad**

Es una no identificabilidad estructural respecto de ese diseño de observación, no un efecto del ruido.

## Escena 6 — La validación pregunta qué ocurre con datos que no ajustamos

**Narración**

El cuaderno genera cincuenta y un instantes de medición entre cero y diez, añade ruido reproducible a ambos estados y reserva una de cada cinco observaciones para validación. Los parámetros se estiman con las restantes. En esta realización, el ajuste recupera tasas muy cercanas a los valores generadores, y el error típico de entrenamiento y el de validación son del mismo tamaño que el ruido que añadimos. Eso es evidencia favorable, no una garantía de que el modelo sea verdadero.

**Dirección visual**

Reproducir semilla 2026, 51 tiempos en [0,10], ruido normal con σ=0.008 y máscara de validación «índice mod 5 = 0» (11 puntos de validación, incluido t=0; 40 de entrenamiento). Mostrar los puntos de entrenamiento, los de validación con otro marcador y las dos trayectorias ajustadas. Separar los residuos por estado. No llamar a esta validación «extrapolación futura»: los puntos están intercalados en el intervalo.

**Formulación y datos en pantalla**

`θ_true=(0.45, 0.18); θ̂≈(0.45165, 0.17907); RMSE de entrenamiento≈0.00802; RMSE de validación≈0.00874; σ del ruido=0.008.`

**Qué debe comprenderse**

Una partición reservada evalúa el ajuste fuera de los datos usados para calibrar, pero aquí no es una prueba temporal futura.

**Fidelidad**

Cifras de las secciones 2 y 3 del Cuaderno 12 re-ejecutadas con SciPy 1.18.1, con la condición inicial impuesta en t=0. Ambos RMSE son del orden de σ, como corresponde a un modelo correcto con ruido gaussiano.

## Escena 7 — Un ajuste pequeño todavía necesita incertidumbre y diagnóstico

**Narración**

El Jacobiano del ajuste tiene dos valores singulares distintos, pero no tan separados como para llamar a este problema mal condicionado. La incertidumbre de los parámetros requiere supuestos sobre el ruido y sobre el diseño del experimento: con ellos, el error estándar de cada tasa resulta mucho menor que su valor, y los valores generadores quedan a una distancia de lo estimado del orden de un error estándar. También hay que inspeccionar los residuos en el tiempo: si dejan una estructura sistemática, puede faltar un mecanismo en el modelo. Menor error no significa automáticamente mayor verdad.

**Dirección visual**

Mostrar los valores singulares 8.98 y 3.93 y la condición local 2.28. Mostrar los errores estándar aproximados de k12 y k2 como barras alrededor de θ̂. Después dibujar dos patrones de residuos: ruido sin estructura y residuo con tendencia; aclarar en pantalla que el segundo es ilustrativo, no una salida del cuaderno.

**Formulación y datos en pantalla**

`Valores singulares de J≈(8.98, 3.93); condición local≈2.28; error estándar≈(0.0021, 0.0009) con σ̂≈0.0081 y (JᵀJ)⁻¹; |θ̂−θ_true|≈(0.8, 1.0) errores estándar.`

**Qué debe comprenderse**

La calibración debe acompañarse de sensibilidad, residuos, hipótesis de ruido e incertidumbre.

**Fidelidad**

Valores singulares y condición de las secciones 2 y 3 del Cuaderno 12 re-ejecutadas; dependen de la escala de los parámetros y de esta realización. Los errores estándar son la aproximación lineal σ̂²(JᵀJ)⁻¹ y suponen ruido independiente y homocedástico.

## Escena 8 — Calibrar es contrastar el modelo con evidencia nueva

**Narración**

En el Cuaderno doce y en la Entrega siete calibrarás modelos dinámicos y reservarás datos para comprobarlos. En el Laboratorio tres calibrarás un modelo epidémico con datos de casos y comprobarás cuándo sus parámetros se pueden identificar. La pregunta final no es solo qué parámetros minimizan el costo. Es si los datos permiten identificarlos, si los residuos respaldan el modelo y si la predicción se mantiene en observaciones que no participaron en el ajuste. Un optimizador encuentra una solución al problema que escribimos; no decide si escribimos el problema correcto.

**Dirección visual**

Cerrar con la secuencia modelo → parámetros → simulación → residuos → Jacobiano → validación. La última imagen muestra la curva predicha y los puntos reservados, con la pregunta «¿qué evidencia faltaría para confiar?». Si se muestra el simulador de calibración, rotularlo como otro modelo (logístico) validado por extrapolación.

**Formulación y datos en pantalla**

`RA6; Cuaderno 12; Entrega 7; simulador_calibracion_dinamica.html (modelo logístico).`

**Qué debe comprenderse**

La confianza en un modelo requiere estructura, identificabilidad, validación e interpretación de incertidumbre.

**Fidelidad**

El Laboratorio 3 calibra un modelo SIR con datos de casos y estudia la identificabilidad de β y γ; el cierre remite al Cuaderno 12, a la Entrega 7 y al laboratorio. La Entrega 7 del estudiante trabaja y′=−ky con observación z=cAe^(−kt), no el modelo de dos compartimentos.

## Notas de fidelidad y límites

### Alcance de esta versión

Guion de narración para revisión editorial. Las cifras de ajuste corresponden al Cuaderno 12 con la condición inicial impuesta en t=0; la versión anterior del cuaderno integraba desde el primer tiempo de entrenamiento (t=0.2), lo que sesgaba k12 y elevaba el RMSE a unas 2.5 veces σ.

### Materiales y simuladores

El Laboratorio 3 calibra un modelo SIR con datos de casos y estudia la identificabilidad de β y γ; el cierre remite al Cuaderno 12, a la Entrega 7 y al laboratorio. `simulador_calibracion_dinamica.html` calibra un modelo logístico (r, K) y valida por extrapolación en t=8 y t=9; no contiene el modelo de dos compartimentos y se presenta como otro modelo.

### Notas de locución

El subíndice de k12 se lee «k uno dos». «Mod» no se pronuncia: la narración dice «una de cada cinco observaciones».

### Desglose de locución

Conteo de palabras de los párrafos de **Narración** a 145 palabras/min; los inicios son provisionales hasta disponer de marcas de tiempo reales de la locución.

| Escena | Palabras | Voz (s) | Inicio provisional |
|---:|---:|---:|---:|
| 1 | 65 | 27 | 0:00 |
| 2 | 76 | 31 | 0:27 |
| 3 | 65 | 27 | 0:58 |
| 4 | 71 | 29 | 1:25 |
| 5 | 70 | 29 | 1:55 |
| 6 | 80 | 33 | 2:24 |
| 7 | 96 | 40 | 2:57 |
| 8 | 70 | 29 | 3:36 |
| Total | 593 | 245 | |
