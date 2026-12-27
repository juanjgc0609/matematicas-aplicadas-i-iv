# Conceptos visuales — V021 — La ley del cambio no es la trayectoria

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se deben mantener consistentes entre escenas.

## S01 — La temperatura inicial no cuenta toda la historia
- **Ancla de voz:** Un componente electrónico acaba de salir de una prueba.
- **Entrada de la acción visual:** «otro componente que también parte»
- **Idea visual:** Abrir con un termograma muy simple de un componente y un termómetro en 85 °C; el ambiente queda marcado en 22 °C. Congelar la lectura inicial. Mostrar dos trayectorias que parten del mismo punto y corresponden a dos componentes distintos (k=0.08 min⁻¹ y k=0.15 min⁻¹), sin adjudicarles todavía una ley. La pregunta aparece antes de que entre la ecuación. No usar sombreado de temperatura espacial: el modelo es de una sola temperatura de estado.
- **Inferencia matemática:** La condición inicial fija el estado de partida, pero la ley de cambio determina la evolución.
- **Datos/fórmulas:** Componente en prueba; T0=85 °C; Ta=22 °C; dos componentes con k=0.08 min⁻¹ y k=0.15 min⁻¹ como comparación conceptual.

## S02 — De la observación a una ley de cambio
- **Ancla de voz:** La variable de estado es la temperatura del componente, el tiempo es la variable independiente y la constante ka mide qué tan rápido responde el componente.
- **Entrada de la acción visual:** «La hipótesis de Newton dice»
- **Idea visual:** Construir el diagrama variable → estado → ley. La flecha de cambio apunta hacia abajo si T>Ta y hacia arriba si T<Ta. Introducir gradualmente dT/dt=−k(T−Ta), k>0. Mostrar unidades: si t está en minutos, k se mide en min⁻¹ (en la Entrega 1, k=0.08 min⁻¹). Separar visualmente variable, parámetro y condición inicial con tres colores fijos que se mantienen en todo el episodio.
- **Inferencia matemática:** La forma del lado derecho codifica el mecanismo: el cambio apunta hacia el equilibrio y su magnitud depende de la distancia a él.
- **Datos/fórmulas:** dT/dt=−k(T−Ta), k>0; T(0)=T0; k en min⁻¹ (Entrega 1: k=0.08 min⁻¹).

## S03 — Una ecuación diferencial admite muchas trayectorias
- **Ancla de voz:** La ecuación por sí sola no indica desde qué temperatura empieza la prueba.
- **Entrada de la acción visual:** «la condición inicial selecciona uno»
- **Idea visual:** Mostrar una familia de curvas solución T(t)=22+(T0−22)e^(−0.08t) para T0 entre 10 y 90 °C; resaltar la curva con T(0)=85. Poner la condición inicial como una chincheta sobre el eje vertical. Escribir y′=f(t,y), y(t0)=y0 y luego adaptarlo a T. Nota visual breve: «ley + estado inicial → trayectoria». No reexplicar el procedimiento de separación de variables.
- **Inferencia matemática:** Un problema de valor inicial contiene la ley y el estado inicial; ambos son parte del modelo.
- **Datos/fórmulas:** y′=f(t,y), y(t0)=y0; familia T(t)=Ta+(T0−Ta)e^(−kt); curva resaltada T(0)=85 °C.

## S04 — El campo de direcciones muestra el comportamiento antes de resolver
- **Ancla de voz:** Cada punto del plano de tiempo y estado tiene asociada una pendiente.
- **Entrada de la acción visual:** «Donde la temperatura del componente coincide»
- **Idea visual:** Construir un campo de segmentos en el plano (t,T) con k=0.08 min⁻¹ y Ta=22 °C. Resaltar la recta horizontal T=Ta. Animar pequeñas curvas tangentes al campo desde distintos valores iniciales (10, 40, 85 °C). No unir segmentos arbitrariamente: cada curva debe seguir la dirección local. Mostrar que las soluciones que comienzan por encima o por debajo se aproximan a Ta.
- **Inferencia matemática:** El campo permite leer tendencias cualitativas y equilibrios sin calcular una fórmula explícita.
- **Datos/fórmulas:** T′=−k(T−Ta); equilibrio T=Ta=22 °C; k=0.08 min⁻¹.

## S05 — La misma condición inicial puede tener destinos muy distintos
- **Ancla de voz:** Para entender por qué la ley importa, comparemos ahora dos modelos matemáticos.
- **Entrada de la acción visual:** «En otro, no lineal, ye prima»
- **Idea visual:** Cortar del modelo térmico a un panel de contraste explícitamente rotulado «otro modelo, no el mismo componente»: y′=y², y(0)=1. Dibujar la curva y=1/(1−t) para 0≤t<1, acercándose a una asíntota vertical en t=1. Mantener el primer modelo como trayectoria acotada en miniatura. La comparación es conceptual; no atribuir y′=y² al componente electrónico.
- **Inferencia matemática:** La existencia puede limitarse a un intervalo maximal; una solución puede explotar en tiempo finito.
- **Datos/fórmulas:** y′=y², y(0)=1; y(t)=1/(1−t), intervalo maximal (−∞,1).

## S06 — Existencia y unicidad responden preguntas distintas
- **Ancla de voz:** La existencia pregunta si hay al menos una solución que satisface el problema.
- **Entrada de la acción visual:** «La unicidad pregunta si hay»
- **Idea visual:** Mostrar dos puertas distintas: «¿existe?» y «¿es única?». Colocar las hipótesis del teorema de Picard–Lindelöf como sello de garantía local y, en letra menor, la de Peano (solo continuidad, solo existencia). Después hacer zoom a la trayectoria de y′=y² que se aproxima a t=1. Mostrar «local no significa global». No presentar el teorema como equivalencia ni como condición necesaria.
- **Inferencia matemática:** Continuidad y condición de Lipschitz local son hipótesis suficientes para existencia y unicidad local; no aseguran existencia global.
- **Datos/fórmulas:** f continua en (t,y) y localmente Lipschitz en y, uniformemente en t, cerca de (t0,y0) ⇒ existencia y unicidad local (solo continuidad ⇒ existencia local, Peano).

## S07 — Un modelo también tiene supuestos y límites
- **Ancla de voz:** La solución matemática responde a las hipótesis que elegimos.
- **Entrada de la acción visual:** «En el enfriamiento supusimos ambiente constante»
- **Idea visual:** Volver al componente. Mostrar tres etiquetas de supuestos: Ta constante, k constante, temperatura uniforme. Desactivar una a una y marcar «el modelo cambia». Evitar mostrar una simulación 3D de gradientes internos, porque la EDO de una sola variable no los describe.
- **Inferencia matemática:** La solución exacta o numérica solo es válida dentro del modelo y sus supuestos.
- **Datos/fórmulas:** Supuestos del modelo de enfriamiento: Ta constante, k constante, temperatura uniforme; no añadir parámetros ausentes.

## S08 — Del estado escalar al sistema de estados
- **Ancla de voz:** Un solo estado basta para algunos procesos.
- **Entrada de la acción visual:** «Esa transición la desarrollaremos en»
- **Idea visual:** El componente se transforma en un esquema de masa y resorte pequeño. Mostrar x(t) y v(t) como dos lecturas de estado; no desarrollar aún la matriz A ni los autovalores (eso pertenece a V023, U2-01). Cerrar con una trayectoria en el plano de estado, rotulada «próximo bloque: sistemas».
- **Inferencia matemática:** El estado debe contener la información suficiente para determinar la evolución dentro del modelo.
- **Datos/fórmulas:** X=(x,v) como anticipo; sin derivar todavía el sistema matricial.
