# V004 — Interpolar: construir lo que falta entre los datos

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U1  
**ID curricular:** `VID-MAI-U1-03`  
**Resultado de aprendizaje:** RA2  
**Cuadernos:** Cuaderno 5 — Raíces de ecuaciones e interpolación  
**Laboratorio:** Laboratorio 1 — Un termómetro digital: de la resistencia a la temperatura (diseño de la tabla de interpolación, escena 10)  
**Entregas:** Entrega 2 — Funciones, error numérico, raíces e interpolación  
**Simuladores:** `simulador_interpolacion.html`  
**Estado:** guion de trabajo v1.6; pendiente de aprobación editorial; sin voz ni animación producidas.  
**Locución estimada:** 988 palabras; 6,81 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Tenemos siete datos y necesitamos estimar un valor entre ellos. Muchas curvas pueden pasar por los mismos puntos. La interpolación construye una función que reproduce los datos conocidos; el fenómeno de Runge muestra que pasar por todos los puntos no garantiza buen comportamiento entre ellos. Dos estrategias —cambiar la ubicación de los nodos o cambiar la familia de funciones— producen respuestas diferentes y preparan la distinción entre interpolar y ajustar.

## Propósito didáctico

Que el estudiante construya e interprete un interpolante (Lagrange, nodos de Chebyshev-Lobatto y splines), reconozca el fenómeno de Runge y distinga interpolar, extrapolar y ajustar, sin confundir la diferencia entre dos modelos con el error verdadero.

## Escena 1 — El valor que no está en la tabla

**Narración**

Tenemos una tabla con siete pares de datos. Sabemos qué valor corresponde a ciertos voltajes, pero necesitamos una estimación en dos coma cinco, justo entre dos filas.

La tabla no contiene esa respuesta. Podríamos unir los puntos con segmentos rectos, construir una curva suave o buscar otra regla. ¿Cuál deberíamos elegir? Antes de calcular, necesitamos entender qué significa reconstruir una función a partir de un conjunto finito de datos.

**Dirección visual**

Mostrar la tabla académica del Cuaderno 05 como siete puntos aislados, sin curva inicial. Un cursor se detiene en `V=2.5` y deja un hueco entre dos nodos. El rótulo «ejercicio académico» permanece visible.

**Formulación y datos en pantalla**

Tabla del Cuaderno 05: `x=[0,1,2,3,4,5,6]`, `y=[0.2,1.5,3.8,6.3,8.9,11.7,14.8]`; consulta en `2.5`. Rótulo «ejercicio académico».

**Fidelidad**

No llamar a la tabla mediciones comerciales ni datos de un instrumento real. El material identifica un ejercicio de estimación con siete datos.

## Escena 2 — Muchas curvas pueden pasar por los mismos puntos

**Narración**

Si dibujamos una curva a través de todos los puntos, todavía no hemos determinado una única función. Podemos construir infinitas curvas que coincidan exactamente en esas siete posiciones y se comporten de maneras distintas entre ellas.

La interpolación polinómica añade una condición: buscamos un polinomio de grado como máximo seis que pase por los siete puntos, siempre que sus abscisas sean distintas. Bajo esa condición, existe un único polinomio interpolante de ese grado.

**Dirección visual**

En el espacio entre los puntos, mostrar varias curvas candidatas que coinciden en los nodos y difieren entre ellos. Después, introducir la restricción «polinomio de grado ≤6» y dejar una única curva resaltada.

**Formulación y datos en pantalla**

Siete abscisas distintas: existe un único polinomio de grado `≤6` que pasa por los siete puntos.

**Fidelidad**

Siete abscisas distintas determinan un único polinomio interpolante de grado a lo sumo seis. No afirmar unicidad entre todas las funciones posibles.

## Escena 3 — Lagrange: construir piezas que se apagan en los otros nodos

**Narración**

¿Cómo se construye ese polinomio? La fórmula de Lagrange combina funciones base. Cada base vale uno en su propio nodo y cero en todos los demás. Al multiplicarla por el dato correspondiente y sumar todas las contribuciones, en cada nodo sobrevive exactamente el valor que le pertenece.

La curva final no aparece por adivinación: está construida para satisfacer, uno por uno, todos los datos de la tabla.

**Dirección visual**

Activar una base de Lagrange por vez. Cada una se ilumina en un nodo y se anula en los restantes. Multiplicarla por su dato y acumular las contribuciones hasta formar el polinomio total.

**Formulación y datos en pantalla**

Propiedad cardinal `L_i(x_j)=δ_ij`.

$$
L_i(x)=\prod_{j\ne i}\frac{x-x_j}{x_i-x_j},\qquad p(x)=\sum_i y_iL_i(x)
$$

**Fidelidad**

Mostrar la propiedad cardinal `L_i(x_j)=δ_ij`. No leer la fórmula símbolo por símbolo en voz.

## Escena 4 — Runge: más nodos pueden empeorar la curva

**Narración**

Ahora cambiemos a una función cuya forma sí conocemos: uno dividido entre uno más veinticinco x al cuadrado, en el intervalo de menos uno a uno.

Tomamos puntos igualmente espaciados y construimos polinomios que pasan exactamente por todos ellos. Al aumentar el número de nodos de once a veintiuno, las oscilaciones cerca de los extremos se vuelven mucho mayores. La aproximación empeora justo donde la función parecía más sencilla.

Es el fenómeno de Runge: más puntos y un polinomio de mayor grado no garantizan por sí solos una mejor aproximación entre los datos.

**Dirección visual**

Una cinta suave representa la función de referencia. Añadir primero 11 nodos equiespaciados, luego 21; el interpolante se arquea bruscamente en los extremos. Mostrar un panel separado del error absoluto para que la función original no quede visualmente aplastada.

**Formulación y datos en pantalla**

`f(x)=1/(1+25x²)` en `[−1,1]`; 11 y 21 nodos equiespaciados; error máximo muestreado en una malla de 200001 puntos: 1.91566 (11 nodos) y 59.82231 (21 nodos).

**Fidelidad**

Función `f(x)=1/(1+25x²)` en `[-1,1]`; errores máximos son máximos muestreados sobre una malla de 200001 puntos, no máximos continuos exactos.

## Escena 5 — La causa y el remedio: mover los nodos

**Narración**

El problema no depende solo del grado. También importa dónde colocamos los puntos. El término de error de la interpolación contiene el producto de las distancias entre el punto de consulta y cada nodo. Con nodos equiespaciados, ese producto puede crecer mucho cerca de los extremos.

Los nodos de Chebyshev se concentran más en esas zonas. Con el mismo número de nodos, la oscilación disminuye de forma drástica. En nuestro experimento con veintiún nodos, el error máximo muestreado cae de aproximadamente cincuenta y nueve coma ocho a menos de dos centésimas.

No cambiamos la función ni el objetivo de interpolar. Cambiamos dónde tomamos los datos.

**Dirección visual**

Mostrar en una franja inferior el producto nodal `ω(x)=∏(x−x_i)` para nodos equiespaciados y Chebyshev-Lobatto. Los puntos migran desde una distribución uniforme a una concentración en los extremos, construida como proyección de puntos de una semicircunferencia. Comparación en escala logarítmica rotulada (59.8 frente a 0.0177 es un factor de unos 3 400 y, en escala lineal común, la curva de Chebyshev no se vería) y un contador de error.

**Formulación y datos en pantalla**

`ω(x)=∏(x−x_i)`. Máximos muestreados, equiespaciados frente a Chebyshev-Lobatto (`chebpts2`): con 11 nodos, 1.91566 frente a 0.13220; con 21 nodos, 59.82231 frente a 0.01774 (escala logarítmica). Resto con N nodos: `f^(N)(ξ)/N!·ω(x)`.

**Fidelidad**

El Cuaderno 05 usa `numpy.polynomial.chebyshev.chebpts2`, que produce nodos Chebyshev-Lobatto. En una malla uniforme de 200001 puntos, para `n=11`, error muestreado: equiespaciados ≈1.91566, Chebyshev-Lobatto ≈0.13220; para `n=21`, equiespaciados ≈59.82231, Chebyshev-Lobatto ≈0.01774. No usar 0.0153 ni 0.109: corresponden a otra implementación/convención o cálculo, no al código exacto del cuaderno. Con N nodos (polinomio de grado ≤N−1) el resto es `f^(N)(ξ)/N! · ∏_{i=1}^{N}(x−x_i)`, con N=11 o 21 en este episodio, bajo las hipótesis de suavidad correspondientes.

## Escena 6 — Otra estrategia: splines cúbicos

**Narración**

Hay otra forma de evitar que un solo polinomio global tenga que resolver todo el intervalo. Dividimos el dominio y construimos un polinomio cúbico en cada tramo. Los segmentos se conectan para que coincidan el valor, la pendiente y la curvatura en los nodos interiores.

Eso es un spline cúbico. No cambia dónde tomamos los datos; cambia la familia de funciones con la que los unimos.

Y todavía queda una decisión: ¿qué condiciones imponemos en los extremos? El spline que usa el cuaderno toma por defecto una condición conocida por su nombre en inglés, not-a-knot, que significa que el segundo nodo y el penúltimo no son verdaderos puntos de unión: los dos primeros tramos forman un mismo polinomio cúbico, y lo mismo ocurre con los dos últimos. Un spline natural impondría, en cambio, curvatura nula en los extremos. Ambas curvas pasan por los mismos datos, pero no tienen que coincidir entre ellos. En dos coma cinco, el primero da aproximadamente cinco coma cero cuatro dos cinco y el natural cinco coma cero cuatro ocho siete. Esa diferencia, de unas seis milésimas, casi triplica la que veremos enseguida entre el spline principal y el polinomio global: la condición de borde también forma parte del modelo.

**Dirección visual**

Hacer zoom en dos tramos y mostrar continuidad de valor, primera y segunda derivada. Luego, superponer spline `not-a-knot` y spline natural sobre la misma tabla; destacar x=2.5 y x=4.5 con una ampliación vertical de las pequeñas diferencias.

**Formulación y datos en pantalla**

Continuidad de valor, pendiente y curvatura en los nodos interiores. En `x=2.5`: not-a-knot ≈5.04252, natural ≈5.04865, diferencia ≈0.00613 (frente a ≈0.00219 entre spline y Lagrange). En `x=4.5`: 10.26864 y 10.26423.

**Fidelidad**

El cuaderno utiliza `scipy.interpolate.CubicSpline` con la condición predeterminada `not-a-knot`. El natural se muestra como contraste diagnóstico; no llamarlo método utilizado por el notebook. Valores con los datos del cuaderno: en x=2.5, not-a-knot≈5.04252 y natural≈5.04865; en x=4.5, not-a-knot≈10.26864 y natural≈10.26423. Ambos interpolan los nodos, pero obedecen condiciones de borde distintas.

La condición not-a-knot equivale a exigir continuidad de la tercera derivada en el segundo y el penúltimo nodo; por eso los dos primeros tramos, y los dos últimos, son un mismo polinomio cúbico. En 2.5, `|S_nat−S_nak|≈0.00613` y `|P−S_nak|≈0.00219`.

## Escena 7 — Dos reconstrucciones muy cercanas no revelan el error verdadero

**Narración**

Volvamos a la tabla académica. En dos coma cinco, el polinomio de Lagrange entrega aproximadamente cinco coma cero cuatro cero tres y el spline not-a-knot cinco coma cero cuatro dos cinco. En cuatro coma cinco, ambos vuelven a dar valores muy cercanos.

Pero la diferencia entre dos interpolantes no es el error verdadero. No conocemos la función que generó esa tabla; solo sabemos que ambos modelos reproducen exactamente sus siete datos. La cercanía entre dos respuestas puede ser tranquilizadora, pero no demuestra que alguna sea la respuesta real.

**Dirección visual**

Dos curvas superpuestas sobre los siete nodos. Proyectar las estimaciones en 2.5 y 4.5; amplificar la diferencia en un panel auxiliar sin distorsionar la escala principal. Mantener el rótulo «comparación entre modelos ≠ error verdadero».

**Formulación y datos en pantalla**

`P(2.5)=5.040332`, `S_nak(2.5)=5.042522`; `P(4.5)=10.268457`, `S_nak(4.5)=10.268638`. Rótulo «comparación entre modelos ≠ error verdadero».

**Fidelidad**

`P(2.5)=5.040332`, `S_not-a-knot(2.5)=5.042522`; `P(4.5)=10.268457`, `S_not-a-knot(4.5)=10.268638`. Redondear en voz; no asignar unidades a la variable de salida.

## Escena 8 — Fuera de los datos, las curvas se separan

**Narración**

Dentro del intervalo observado, los puntos sujetan las reconstrucciones. Fuera de él, ya no estamos interpolando: estamos extrapolando. Tres curvas que coinciden en los siete datos pueden dar respuestas distintas poco después del último nodo.

En siete coma cinco, el polinomio global predice alrededor de veinte coma cincuenta y siete; el spline not-a-knot, veinte coma veintitrés; y el natural, diecinueve coma treinta y dos. Más allá del intervalo, las diferencias ya no son pequeñas.

La extrapolación depende mucho más de las hipótesis del modelo. No basta con prolongar una curva suave y asumir que seguirá describiendo el fenómeno.

**Dirección visual**

Mover la cámara desde el intervalo `[0,6]` hacia x=7.5 y, después, hacia x=−0.5. Las tres curvas se separan de forma visible. Rótulo persistente «extrapolación — fuera del intervalo de datos».

**Formulación y datos en pantalla**

En `x=7.5`: Lagrange ≈20.5696, not-a-knot ≈20.2273, natural ≈19.3221. En `x=−0.5`: 0.5571, 0.2291 y −0.3544. Rótulo «extrapolación — fuera del intervalo de datos».

**Fidelidad**

Con la tabla del Cuaderno 05, en x=7.5: Lagrange≈20.5696, not-a-knot≈20.2273 y natural≈19.3221; en x=−0.5: 0.5571, 0.2291 y −0.3544, respectivamente. Son salidas de modelos extrapolados, no valores conocidos de una función real.

## Escena 9 — Interpolar no es ajustar

**Narración**

Cuando los datos contienen errores de medición, quizá no queramos una curva que pase exactamente por cada punto. Queremos representar la tendencia general sin perseguir cada fluctuación. Eso es lo que hace un ajuste por mínimos cuadrados: elige parámetros para minimizar la suma de los cuadrados de los residuos.

La interpolación reproduce los datos conocidos; el ajuste busca una tendencia que puede no atravesar todos los puntos. Al final del curso calibrarás un modelo de enfriamiento con datos medidos: allí el objetivo no es interpolar cada observación, sino estimar un parámetro.

**Dirección visual**

Dividir la pantalla: una curva interpolante atraviesa todos los puntos; una recta ajustada no necesariamente lo hace. Mantener visible un punto alejado del conjunto y mostrar su influencia sin borrarlo.

**Formulación y datos en pantalla**

Interpolación: la curva pasa por todos los puntos. Mínimos cuadrados: parámetros que minimizan `Σ r_i²`. Datos sintéticos rotulados como tales.

**Fidelidad**

La tabla del Cuaderno 5 es un ejercicio matemático; el conjunto de esta escena es sintético y se rotula así. La calibración mencionada es la del Cuaderno 12. Mínimos cuadrados minimiza `Σ r_i²`; la suma con signo de los residuos no está acotada inferiormente y no sirve como criterio.

## Escena 10 — Una curva es una hipótesis entre los datos

**Narración**

Interpolar permite llenar huecos, pero cada reconstrucción lleva supuestos. Lagrange, Chebyshev y los splines ofrecen maneras distintas de construir una función a partir de puntos. El ajuste responde a otra pregunta: qué tendencia representa mejor datos con errores.

En el Laboratorio uno diseñarás la tabla de un termómetro digital: decidirás cuántos puntos guardar y en qué variable interpolar para que el error no pase de una décima de grado. Cuando una curva atraviese una tabla, no preguntes solo si pasa por los puntos. Pregunta qué hace entre ellos y qué evidencia respalda su forma.

**Dirección visual**

Reunir los nodos, el polinomio global, el spline por tramos y la recta ajustada como cuatro respuestas a preguntas distintas. Luego una tabla de pares resistencia–temperatura con la interpolación lineal entre dos pares. Terminar con `simulador_interpolacion.html`, donde se pueden cambiar la función, el número y la distribución de los nodos.

**Formulación y datos en pantalla**

Cuatro respuestas a preguntas distintas: nodos, polinomio global, spline por tramos y recta ajustada. Cota de la interpolación lineal por tramo: h²/8·max|f''|. Requisito del Laboratorio 1: error menor que 0,1 °C.

**Fidelidad**

No mostrar una «curva verdadera» salvo en el experimento sintético de Runge, donde la función generadora es conocida. No dar el número de puntos de la tabla del laboratorio, que es la respuesta que debe encontrar cada equipo.

## Notas de fidelidad y límites

### Cierre editorial

Las cifras de Runge son máximos muestreados con la implementación exacta del Cuaderno 05. La tabla de siete datos se identifica como ejercicio académico. El spline principal es `not-a-knot`; el spline natural se presenta únicamente como contraste de condiciones de borde. No usar la diferencia entre interpolantes como error verdadero.

### Ubicación curricular

El episodio pertenece a la Unidad 1, junto al Cuaderno 05. El mapa general de Manim no enumera una entrada explícita de interpolación; se conserva la ubicación del catálogo.

### Guía de pronunciación

Chebyshev: «chébishef». Lagrange: «lagránsh». Runge: «rúngue». Spline: «esplain». Not-a-knot: «not a not».

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra de la locución real; las retenciones de `hold_or_read_time` se suman en el montaje.
