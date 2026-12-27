# V014 — Cuando una solución no merece confianza

**Curso:** Matemáticas Aplicadas III  
**Unidad:** U1  
**ID curricular:** `VID-MAIII-U1-01`  
**Resultado de aprendizaje:** RA1  
**Cuadernos:** Cuaderno 01 (sistemas lineales y matrices)  
**Laboratorio:** Laboratorio 1 — Condicionamiento y análisis de perturbaciones (absorbancia de tres colorantes: condicionamiento, perturbaciones y elección de longitudes de onda)  
**Entregas:** Entrega 1 — Sistemas lineales, rango y condicionamiento  
**Simuladores:** `simulador_condicionamiento.html`  
**Estado:** guion en revisión de narración; sin voz, animatic ni render  
**Locución estimada:** 874 palabras; 6,03 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede un sistema producir un residuo prácticamente cero y, aun así, entregar una solución que se aleja de la verdadera? El episodio sigue una misma idea: resolver no equivale todavía a confiar.

## Propósito didáctico

Que el estudiante distinga tres diagnósticos de un sistema lineal (información disponible medida por el rango, ajuste medido por el residuo y sensibilidad medida por el número de condición) y los use para decidir cuándo una solución calculada merece confianza, apoyándose en el ejemplo con pivoteo del Cuaderno 01 y en la matriz de Hilbert de orden doce.

## Escena 1 — La respuesta parece perfecta

**Narración**

Tres sensores reciben mezclas de tres señales desconocidas. No vemos directamente las señales originales: solo observamos tres lecturas, una por sensor. El modelo nos dice cómo se combinan. Si conocemos esa combinación, podemos intentar reconstruir lo que entró.

La computadora entrega tres números. Los sustituimos en el modelo, y las lecturas se reproducen casi exactamente. El residuo es diminuto. Parece que el problema está resuelto.

Pero hay una pregunta más incómoda: ¿eso demuestra que recuperamos bien las señales originales? Antes de responder, quédate con esta diferencia. Una solución puede reproducir los datos y, sin embargo, ser muy sensible a pequeñas perturbaciones.

**Dirección visual**

Abrir con tres señales de entrada ocultas que se mezclan en tres canales. No representar sensores reales ni unidades físicas: es un modelo esquemático. Aparecen las tres lecturas y una solución calculada; el residuo se contrae hasta verse casi nulo. Congelar antes de revelar la pregunta. Los mismos tres canales se condensan en el flujo de la escena 2 y regresan en la escena 8.

**Formulación y datos en pantalla**

Esquema A x = b sin valores numéricos: tres señales x₁, x₂, x₃; tres lecturas b₁, b₂, b₃; barra «residuo ≈ 0». Rótulo fijo: «Ilustración esquemática sin escala: no son sensores ni unidades reales».

**Qué debe comprenderse**

Que un residuo diminuto solo dice que las ecuaciones se satisfacen; no garantiza que la reconstrucción sea correcta.

**Fidelidad**

El esquema de sensores es conceptual: no se le atribuyen cifras, unidades ni una matriz concreta. Ninguna cifra de Hilbert o del Cuaderno 01 se usa aquí.

## Escena 2 — Del sistema directo al problema inverso

**Narración**

En el sentido directo, la operación es sencilla: tomamos un vector de entrada, lo transformamos mediante una matriz y obtenemos un vector de salida. En símbolos, la relación es A por equis igual a be.

La matriz describe cómo se mezclan las componentes. El vector equis contiene lo que queremos conocer, y el vector be reúne las observaciones. El problema inverso recorre el camino al revés: a partir de be y del modelo A, buscamos equis.

La dificultad no está solamente en hacer las cuentas. Primero debemos preguntar si existe una solución, si es única y si los datos permiten determinarla de manera estable. Son tres preguntas diferentes.

**Dirección visual**

Mostrar el flujo x → A → b y luego invertir la cámara o la dirección de las flechas para plantear la reconstrucción. Separar las etiquetas «existencia», «unicidad» y «sensibilidad» en tres preguntas, no como una lista decorativa. La matriz permanece como objeto central.

**Formulación y datos en pantalla**

x → A → b; Ax = b; rótulos «¿existe?», «¿es única?», «¿es estable frente a los datos?».

**Qué debe comprenderse**

Que invertir el flujo plantea tres preguntas distintas y que calcular no responde ninguna por sí solo.

**Fidelidad**

Invertir el flujo no equivale a calcular A⁻¹; las tres preguntas son independientes.

## Escena 3 — Un pivote que obliga a cambiar de fila

**Narración**

Dejemos por un momento el esquema de los tres sensores. Ahora usamos un ejemplo numérico independiente del Cuaderno uno. La matriz tiene tres filas y tres columnas, y su primera entrada es cero. Si empezáramos la eliminación dividiendo por ese elemento, nos detendríamos antes de comenzar.

Pero el sistema sí tiene solución. Al intercambiar filas, aparece un pivote útil. La factorización P, L, U —una permutación, una triangular inferior y una triangular superior— registra ese intercambio y separa el cálculo en dos sistemas triangulares: primero resolvemos hacia adelante y después hacia atrás.

En este ejemplo, el vector original es uno, dos y menos uno; las observaciones resultan tres, tres y uno. La sustitución confirma la solución. No necesitamos calcular la inversa explícita: resolvemos el sistema utilizando la estructura de la matriz.

**Dirección visual**

TRANSICIÓN 1 — rotular brevemente «Ejemplo numérico del Cuaderno 1; no es la matriz del esquema de sensores». Sustituir el flujo conceptual por la matriz exacta A=[[0,2,1],[1,1,0],[2,0,1]], x=[1,2,−1], b=[3,3,1]. Animar intercambio de filas, pivoteo y factorización A=P L U. Mantener la convención de SciPy `A=P@L@U`. Después de mostrar la sustitución, congelar el ejemplo y preparar el salto a rango.

**Formulación y datos en pantalla**

A=[[0,2,1],[1,1,0],[2,0,1]], x=[1,2,−1], b=Ax=[3,3,1]. P=[[0,1,0],[0,0,1],[1,0,0]], L=[[1,0,0],[0,1,0],[0.5,0.5,1]], U=[[2,0,1],[0,2,1],[0,0,−1]], con A=P·L·U (convención de scipy.linalg.lu). Pᵀb=[1,3,3]; Ly=Pᵀb da y=[1,3,1]; Ux=y da x=[1,2,−1].

**Qué debe comprenderse**

Que el pivoteo cambia el orden de las ecuaciones, no la solución, y que se resuelve sin formar la inversa.

**Fidelidad**

Ejemplo del Cuaderno 01, independiente del esquema de sensores; convención A = P·L·U de SciPy.

## Escena 4 — ¿Hay solución, una sola o muchas?

**Narración**

El número de ecuaciones y el número de incógnitas dan pistas, pero no deciden por sí solos la compatibilidad. Un sistema con más ecuaciones que incógnitas puede tener solución exacta; uno con menos ecuaciones puede ser incompatible. Lo decisivo es la relación entre las columnas, el rango y el vector observado.

El rango cuenta cuántas direcciones independientes aporta la matriz. Si faltan direcciones, distintas entradas pueden producir la misma salida, o puede que una salida ni siquiera pertenezca al espacio que la matriz puede generar.

Por eso la forma escalonada y los pivotes no son solo un procedimiento: revelan qué información está disponible y qué parte del problema no puede determinarse.

**Dirección visual**

Comparar una imagen columna completa con una imagen de rango reducido: una salida queda dentro del espacio generado y otra fuera. No mostrar «m > n = incompatible» ni «m < n = infinitas soluciones» como reglas automáticas. La animación debe vincular rango con direcciones independientes.

**Formulación y datos en pantalla**

Panel izquierdo: A del Cuaderno 01, rango 3, C(A)=R³. Panel derecho: A₁=[[1,−2,−2],[3,−6,−6]], rango 1, C(A₁)=recta generada por (1,3), dim N(A₁)=2; b_dentro=(2,6)=A₁·(2,0,0) es compatible; b_fuera=(1,0) es incompatible (menor residuo posible ‖A₁x−b‖₂≈0.9487).

**Qué debe comprenderse**

Que el rango cuenta direcciones independientes y que la compatibilidad depende de si b está en el espacio columna.

**Fidelidad**

No se muestran reglas automáticas del tipo «más ecuaciones que incógnitas implica incompatible». A₁ es la matriz de V015 y del Cuaderno 02.

## Escena 5 — Hilbert: otro sistema, otra pregunta

**Narración**

Ahora cambiamos de ejemplo una segunda vez. Dejamos atrás el sistema pequeño del cuaderno y construimos deliberadamente una matriz de Hilbert de orden doce. No representa los sensores de la apertura: es una prueba numérica diseñada para estudiar sensibilidad.

Generamos las observaciones desde un vector conocido cuyas doce componentes valen uno. La computadora devuelve un residuo relativo cercano a uno por diez a la menos dieciséis. Parece una respuesta perfecta. Sin embargo, la solución calculada se aparta de la verdadera en alrededor de un trece por ciento.

No es una contradicción. El residuo mide qué tan bien la solución calculada satisface las ecuaciones. El error hacia delante mide qué tan cerca está de la solución verdadera. Cuando la matriz está muy mal condicionada, ambas cantidades pueden contar historias muy distintas.

**Dirección visual**

TRANSICIÓN 2 — mostrar un rótulo de capítulo «Caso numérico deliberadamente mal condicionado: Hilbert 12». No transformar visualmente la matriz 3×3 anterior en Hilbert 12 como si fuera el mismo sistema; hacer un corte de experimento. Mostrar x_true=1₁₂, b=H₁₂x_true. Dos indicadores independientes: residuo relativo ≈1.15×10⁻¹⁶ y error relativo hacia delante ≈0.12894; κ₂(H₁₂)≈1.71×10¹⁶ (valor exacto; en doble precisión np.linalg.cond da ≈1.6×10¹⁶ y depende de la biblioteca). Etiquetar los valores como resultados de doble precisión y ejemplo numérico.

**Formulación y datos en pantalla**

H₁₂[i,j]=1/(i+j−1), i,j=1…12; x_true=(1,…,1); b=H₁₂·x_true. En doble precisión: residuo relativo ‖H₁₂x̂−b‖₂/‖b‖₂≈1.15×10⁻¹⁶; error relativo hacia delante ‖x̂−x_true‖₂/‖x_true‖₂≈0.129 (≈13 %); κ₂(H₁₂)≈1.71×10¹⁶ (valor exacto, calculado con 50 dígitos; np.linalg.cond en doble precisión devuelve ≈1.6×10¹⁶ y depende de la biblioteca).

**Qué debe comprenderse**

Que un residuo del orden del redondeo puede coexistir con un error del trece por ciento cuando la condición es enorme.

**Fidelidad**

Cifras de doble precisión; el valor de κ₂ es el exacto y el de np.linalg.cond no es reproducible entre bibliotecas. Hilbert es una prueba numérica, no el sistema de sensores ni la continuación del ejemplo del Cuaderno 01.

## Escena 6 — Qué significa estar mal condicionado

**Narración**

El número de condición resume cuánto puede amplificarse una perturbación relativa, en el peor caso, al resolver el problema. No es el error de esta ejecución ni una predicción exacta para cualquier perturbación; es una medida de sensibilidad del problema.

En el simulador puedes acercar dos columnas de una matriz hasta que casi apunten en la misma dirección. Cuando eso ocurre, distinguir sus contribuciones se vuelve difícil. Una pequeña variación en los datos puede provocar un cambio mucho mayor en la solución.

El método numérico importa, pero no puede fabricar información que el problema no contiene. Una factorización estable ayuda a calcular mejor; no transforma un problema intrínsecamente sensible en uno bien condicionado.

**Dirección visual**

Conectar la escena de Hilbert con el control ε del simulador: dos columnas casi alineadas, una perturbación δ en el vector b y el cambio de solución. Usar escala logarítmica para comparar órdenes de magnitud. La animación no debe sugerir que el número de condición es igual al error observado.

**Formulación y datos en pantalla**

A=[[1,1],[1,1+ε]], b=[2,2+δ] (simulador de condicionamiento). Sin perturbación x=(2,0). ε=0.1, δ=0.02: x=(1.8,0.2), κ₂(A)≈42.08. ε=0.01, δ=0.02: x=(0,2), κ₂(A)≈402.0. Cota: ‖Δx‖/‖x‖ ≤ κ₂(A)·‖Δb‖/‖b‖.

**Qué debe comprenderse**

Que la condición mide cuánto puede amplificarse una perturbación relativa en el peor caso; no es el error de una corrida.

**Fidelidad**

El número de condición es una cota de peor caso; la animación no lo iguala al error observado. Cifras reproducibles con el simulador y el script de verificación.

## Escena 7 — Tres diagnósticos, tres preguntas

**Narración**

Antes de confiar en una solución, conviene separar tres diagnósticos. El rango pregunta si hay información suficiente para determinar las incógnitas. El residuo pregunta qué tan bien la solución reproduce las ecuaciones observadas. El condicionamiento pregunta cuánto puede cambiar la solución si cambian ligeramente los datos.

Ninguno sustituye a los otros. Un residuo pequeño no demuestra que la solución sea precisa; una matriz invertible no garantiza que invertirla sea numéricamente seguro; y un número de condición alto no significa que toda ejecución vaya a fallar de la misma manera.

Resolver un sistema es el comienzo del análisis, no su conclusión.

**Dirección visual**

Tres paneles coordinados con una misma solución: rango, residuo y κ. Mostrar una pregunta concreta en cada panel. Evitar un tablero cargado de fórmulas; la voz introduce cada diagnóstico antes de que aparezca su expresión.

Usar Hilbert 12 en los tres paneles: rango exacto 12 (H₁₂ es definida positiva), pero np.linalg.matrix_rank con la tolerancia por defecto devuelve 11; residuo relativo 1.15×10⁻¹⁶; κ₂≈1.71×10¹⁶.

**Formulación y datos en pantalla**

Hilbert 12: rango exacto 12 (H₁₂ es definida positiva); np.linalg.matrix_rank con la tolerancia por defecto devuelve 11; residuo relativo ≈1.15×10⁻¹⁶; κ₂≈1.71×10¹⁶.

**Qué debe comprenderse**

Que ningún diagnóstico sustituye a los otros y que el rango numérico ya avisa del problema.

**Fidelidad**

El rango numérico depende de la tolerancia; la escena no rotula «rango 12» sin esa aclaración.

## Escena 8 — De la solución a la confianza

**Narración**

En el simulador de condicionamiento no basta con pulsar un botón y copiar una respuesta. Tendrás que modificar una perturbación, observar cómo cambia la solución y explicar qué evidencia permite confiar —o no— en ella. En el Laboratorio uno tendrás que justificar esa decisión con evidencia cuantitativa.

La próxima vez que un programa te entregue muchos decimales, no preguntes solamente si el residuo es pequeño. Pregunta también cuánta información había en el sistema y qué tan sensible es la respuesta.

**Dirección visual**

Regresar al modelo de tres señales de la apertura. La respuesta final aparece acompañada de los tres diagnósticos; no aparece una etiqueta binaria de «correcto/incorrecto». Cerrar con la pregunta transferible, dejando el simulador como invitación a explorar.

**Formulación y datos en pantalla**

Tarjeta «rango · residuo · condición»; controles del simulador «Separación ε» y «Perturbación δ en b₂»; pregunta final «¿Cuánta información había y qué tan sensible es la respuesta?».

**Qué debe comprenderse**

Que confiar en una solución exige declarar información, ajuste y sensibilidad.

**Fidelidad**

El Laboratorio 1 trabaja la absorbancia de tres colorantes; la escena no muestra sus datos y la narración solo anuncia que allí se justifica la confianza con evidencia.

## Notas de fidelidad y límites

- El sistema 3×3 es el ejemplo del Cuaderno 01: `A=[[0,2,1],[1,1,0],[2,0,1]]`, `x=[1,2,−1]`, `b=[3,3,1]`; la factorización sigue la convención `A = P @ L @ U` de `scipy.linalg.lu`.
- El sistema de Hilbert de orden 12 usa `x_true = ones(12)`. En doble precisión se obtiene residuo relativo ≈ 1.1461×10⁻¹⁶ y error relativo ≈ 0.12894. El número de condición exacto es κ₂ ≈ 1.7132×10¹⁶ (σ_max ≈ 1.79537, σ_min ≈ 1.04795×10⁻¹⁶, calculados con 50 dígitos); `np.linalg.cond` en doble precisión devuelve ≈1.6×10¹⁶ y su valor depende de la biblioteca porque σ_min está al nivel del redondeo.
- `np.linalg.matrix_rank(hilbert(12))` devuelve 11 con la tolerancia por defecto, aunque el rango exacto es 12.
- La matriz de Hilbert es un ejemplo de condicionamiento, no una aplicación física; el esquema de sensores de la apertura es una ilustración sin cifras.
- Simulador de condicionamiento: `A=[[1,1],[1,1+ε]]`, `b=[2,2+δ]`; con δ = 0.02, ε = 0.1 da x = (1.8, 0.2) y κ₂ ≈ 42.08; ε = 0.01 da x = (0, 2) y κ₂ ≈ 402.0.
- No afirmar que el número de ecuaciones determina la compatibilidad por sí solo.
- El Laboratorio 1 (absorbancia de tres colorantes) mide número de condición y errores bajo perturbación; la narración remite al simulador para la exploración y al laboratorio para la justificación con evidencia.

### Duración orientativa

La narración suma 874 palabras: 6,03 min a 145 palabras/min, sin pausas ni retenciones. Los tiempos de inicio del storyboard (`provisional_start_145ppm`) se derivan de ese ritmo y son provisionales hasta disponer de marcas de tiempo reales de la locución grabada.
