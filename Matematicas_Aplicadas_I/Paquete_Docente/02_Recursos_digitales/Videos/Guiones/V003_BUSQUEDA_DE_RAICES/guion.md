# V003 — Encontrar una raíz: cómo decide una calculadora

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U1  
**ID curricular:** `VID-MAI-U1-02`  
**Resultado de aprendizaje:** RA2  
**Cuadernos:** Cuaderno 03 — Funciones, límites y continuidad (teorema del valor intermedio); Cuaderno 05 — Raíces de ecuaciones e interpolación; Cuaderno 7 — Aproximación local, polinomios de Taylor y método de Newton (adelanto de la Unidad 2)  
**Laboratorio:** Laboratorio 1 — Calibración de un sensor e incertidumbre de medición (contraste: calibración lineal)  
**Entregas:** Entrega 2 — Resolución de raíces e interpolación; Entrega 3 — Aproximaciones, sucesiones y raíces  
**Simuladores:** `simulador_raices.html` (bisección y secante); `simulador_tangente_newton.html`  
**Estado:** guion de trabajo v1.6; pendiente de aprobación editorial; sin voz ni animación producidas.  
**Locución estimada:** 952 palabras; 6,57 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Una calculadora puede encontrar una raíz sin que el usuario escriba una fórmula simbólica para cada caso. ¿Qué hace para llegar a ella y qué puede salir mal? El episodio utiliza `x³−x−1=0` como problema de referencia del Cuaderno 05, no como ejemplo de una ecuación imposible de resolver por fórmulas. Compara existencia, bisección, punto fijo, Newton, secante y Brent, poniendo el foco en las hipótesis, los fallos y el costo de las evaluaciones.

## Propósito didáctico

Que el estudiante separe existencia y unicidad de una raíz, comprenda qué garantiza cada método (bisección, punto fijo, secante y Brent, con Newton como adelanto de la Unidad 2) y compare su costo por evaluaciones sin convertir una ejecución en un ranking universal.

## Escena 1 — ¿Cómo encuentra una calculadora ese número?

**Narración**

Escribes una ecuación en una calculadora y, después de un instante, aparece una raíz con varios decimales. ¿De dónde salió ese número? ¿La máquina probó valores al azar? ¿Dibujó la curva? ¿O construyó una secuencia de aproximaciones cada vez mejor?

En el video anterior, la iteración de Herón nos llevó a la raíz cuadrada de dos. Era un caso particular de Newton. Ahora usemos una ecuación distinta, x al cubo menos x menos uno igual a cero, para comparar varias estrategias y descubrir por qué algunas necesitan una garantía y otras dependen mucho del punto de partida.

**Dirección visual**

Abrir con una pantalla de calculadora que recibe la ecuación y devuelve `1.3247…`; congelar el número antes de mostrar el algoritmo. Recuperar la iteración de Herón de V002 y transformarla en una curva cúbica. Una única ecuación se mantiene durante el episodio.

**Formulación y datos en pantalla**

`x³−x−1=0` en la pantalla de la calculadora; resultado `1.3247…`.

**Fidelidad**

El cúbico tiene una fórmula algebraica cerrada (Cardano); no afirmar que sea imposible despejar. Se utiliza como problema de referencia para comparar algoritmos numéricos generales y condiciones de convergencia.

## Escena 2 — Una raíz es un cero

**Narración**

Resolver la ecuación significa encontrar un valor de x que haga que la función valga cero. Para nuestro ejemplo, definimos f de x como x al cubo menos x menos uno. La raíz es el punto donde la curva corta el eje horizontal.

La calculadora no necesita dibujar toda la curva para ejecutar un método, pero la gráfica nos permite ver qué estamos buscando: un número que hace desaparecer el residuo de la ecuación. El objetivo no es producir decimales por producirlos; es encontrar un cero con una tolerancia y una justificación.

**Dirección visual**

Transformar la ecuación en la curva `f(x)`. La línea `y=0` aparece como referencia y la intersección en torno a 1.3247 queda marcada. Mostrar residuo `|f(x)|` como distancia vertical al eje, sin equipararlo todavía con error verdadero.

**Formulación y datos en pantalla**

`f(x)=x³−x−1`; raíz `x*≈1.3247179572`; residuo `|f(x)|` como distancia vertical al eje.

**Fidelidad**

Usar `f(x)=x³−x−1`. La raíz numérica es aproximadamente 1.3247179572. Distinguir residuo de error verdadero, enlazando con V002.

## Escena 3 — ¿Podemos garantizar que existe?

**Narración**

Miremos el intervalo entre uno y dos. En el extremo izquierdo, la función vale menos uno. En el derecho, vale cinco. Como la función es continua y cambia de signo, el teorema del valor intermedio garantiza que hay al menos una raíz dentro.

Eso todavía no demuestra que sea la única. Para este intervalo podemos comparar dos puntos cualesquiera: al restar sus valores, la diferencia se factoriza y muestra que el punto de la derecha siempre tiene el valor más alto. La función crece de manera estricta. Por eso no puede cruzar el eje más de una vez. Existencia y unicidad son preguntas distintas, y cada una necesita su argumento.

**Dirección visual**

Encerrar `[1,2]`, marcar `f(1)=-1` y `f(2)=5`; después tomar dos puntos `a<b` del intervalo y mostrar la factorización `f(b)−f(a)=(b−a)(a²+ab+b²−1)`; como `a²+ab+b²≥3` en `[1,2]`, la diferencia es positiva. No inferir unicidad únicamente del cambio de signo.

**Formulación y datos en pantalla**

`f(1)=−1`, `f(2)=5`: continuidad y cambio de signo garantizan al menos una raíz. `f(b)−f(a)=(b−a)(a²+ab+b²−1)`, con `a²+ab+b²≥3` si `1≤a<b≤2`: a lo sumo una raíz.

**Fidelidad**

Continuidad y cambio de signo garantizan al menos una raíz; monotonía estricta en `[1,2]` justifica como máximo una raíz en ese intervalo. Se argumenta sin derivadas: `f(b)−f(a)=(b−a)(a²+ab+b²−1)>0` si `1≤a<b≤2`, porque `a²+ab+b²≥3`. La justificación con `f'(x)=3x²−1>0` corresponde a la Unidad 2.

## Escena 4 — Bisección: una garantía que se estrecha

**Narración**

El método de bisección empieza con un intervalo donde la función cambia de signo. Calcula el punto medio. Si el cambio de signo queda entre el extremo izquierdo y el punto medio, conserva esa mitad. Si queda entre el punto medio y el extremo derecho, conserva esa otra mitad. En ambos casos mantiene el subintervalo que todavía encierra una raíz.

Después repite. Cada paso reduce a la mitad la longitud del intervalo. No necesita una buena conjetura inicial dentro de ese intervalo: necesita continuidad y un cambio de signo en los extremos.

**Dirección visual**

Representar el intervalo como un pasillo que se estrecha. En cada iteración, mostrar los signos en los extremos y el signo del punto medio; iluminar únicamente el subintervalo con cambio de signo. El ancho se reduce por `2⁻ⁿ`.

**Formulación y datos en pantalla**

`m=(a+b)/2`; se conserva `[a,m]` si `f(a)f(m)<0` y `[m,b]` si `f(m)f(b)<0`; ancho tras n pasos `(b−a)/2ⁿ`.

**Fidelidad**

Para ambas ramas se conserva el subintervalo con producto de signos negativo. No decir «la otra mitad» sin especificar la condición. Después de n iteraciones, el ancho es `(b−a)/2ⁿ`.

## Escena 5 — Punto fijo: dos ecuaciones equivalentes, dos destinos

**Narración**

Podemos reorganizar la misma ecuación para escribirla como x igual a g de x. La solución será un punto donde la gráfica de g cruce la recta ye igual a x. Pero una ecuación equivalente no garantiza que la iteración converja.

Para este problema, la transformación g de x igual a la raíz cúbica de x más uno contrae las distancias dentro del intervalo entre uno y dos. Desde uno coma cinco, las iteraciones se acercan a la raíz y cumplen una tolerancia de una diezmilmillonésima en catorce pasos.

Ahora probemos otra reorganización algebraicamente equivalente: g de x igual a x al cubo menos uno. Desde el mismo inicio, las iteraciones se disparan. La solución de la ecuación no cambió; cambió la regla que usamos para buscarla.

**Dirección visual**

Dos telarañas parten de `x₀=1.5` sobre el mismo gráfico `y=x`. En la primera, `g(x)=(x+1)^(1/3)` converge hacia el cruce. En la segunda, `g(x)=x³−1` sale rápidamente del encuadre; una etiqueta persistente dice «misma ecuación, distinta iteración». Mostrar el límite `|g'|<1` solo para la transformación contractiva.

**Formulación y datos en pantalla**

`x_(n+1)=g(x_n)`, `x₀=1.5`. `g₁(x)=(x+1)^(1/3)`, `|g₁'|≤0.210` en `[1,2]`: converge en 14 pasos con tolerancia `10⁻¹⁰`. `g₂(x)=x³−1`, `|g₂'(r)|≈5.26`: diverge. Rótulo «misma ecuación, distinta iteración».

**Fidelidad**

En `[1,2]`, `g([1,2])⊂[1,2]` y `|g'(x)|≤1/(3·2^(2/3))≈0.210<1`; eso da una condición suficiente de convergencia. La transformación `x³−1` tiene `|g'(r)|≈5.26>1` en la raíz y no es contractiva allí. No afirmar que toda transformación equivalente converge.

El punto fijo no está implementado en los cuadernos actuales: las 14 iteraciones salen del script de verificación, con control de paso y de residuo del mapa `≤10⁻¹⁰` (con `10⁻⁸` serían 11).

## Escena 6 — Newton: una tangente puede acertar… o fallar

**Narración**

Ahora, un adelanto de la Unidad dos, donde construiremos la derivada. Newton usa la pendiente local para proponer el siguiente valor. Desde una aproximación actual, dibuja la tangente a la curva y toma dónde esa recta corta el eje horizontal. Repite el proceso.

Con el inicio uno coma cinco, nuestro ejemplo llega a la raíz en cinco iteraciones con la rutina de Newton del Cuaderno diez. Si empezamos en cero coma cinco, tarda veintiuna. Y si colocamos el punto inicial donde la derivada se hace cero, la tangente es horizontal y la fórmula de Newton no puede dividir por esa pendiente. El método no es una máquina infalible; su rapidez depende de la función y del inicio.

**Dirección visual**

Primero construir tangentes sucesivas desde `x₀=1.5`. Luego desplazar el punto a `x₀=1/√3`, donde `f'(x₀)=0`; la tangente queda horizontal y el siguiente paso no está definido. En una nota secundaria, indicar que desde `x₀=0.5` este ejemplo tarda 21 iteraciones, frente a cinco desde 1.5.

Rótulo persistente «Adelanto — Unidad 2» en la esquina superior izquierda durante toda la escena.

**Formulación y datos en pantalla**

`x_(n+1)=x_n−f(x_n)/f'(x_n)`. Desde `x₀=1.5`: 5 iteraciones; desde `x₀=0.5`: 21. En `x₀=1/√3`, `f'(x₀)=0`: tangente horizontal. Rótulo «Adelanto — Unidad 2».

**Fidelidad**

`x_(n+1)=x_n−f(x_n)/f'(x_n)`. En `x₀=1/√3`, `f'(x₀)=0` en aritmética exacta; en coma flotante `|f'(x₀)|≈2.2×10⁻¹⁶`, por debajo de la guarda `10⁻¹⁴` de `newton_raphson` (Cuaderno 7), que detiene la rutina. Con `newton_raphson` del Cuaderno 7 (tolerancias `10⁻⁸`) se obtienen 5 iteraciones desde 1.5 y 21 desde 0.5; con `10⁻¹⁰`, las mismas. La cuenta depende de tolerancias y de la implementación. No convertir un fallo concreto en afirmación de que Newton siempre falla.

La escena es un adelanto: la derivada y la recta tangente se formalizan en la Unidad 2 (Cuadernos 06 y 10); el Cuaderno 05 remite Newton al Cuaderno 7.

## Escena 7 — Secante y Brent: reducir el costo sin perder el contexto

**Narración**

La secante evita calcular una derivada explícita. En lugar de una tangente, usa la recta que pasa por dos aproximaciones anteriores. Puede avanzar rápido, pero no conserva por sí sola la misma garantía de un intervalo con cambio de signo.

Brent combina pasos de bisección con aproximaciones por secante e interpolación cuadrática inversa. Cuando se trabaja con un intervalo válido, utiliza pasos rápidos si son seguros y regresa a bisección cuando hace falta conservar el encierro. No es simplemente el método más rápido: es una estrategia híbrida que intenta equilibrar rapidez y robustez.

**Dirección visual**

Panel izquierdo: la secante une dos aproximaciones y propone el siguiente corte con el eje. Panel derecho: Brent alterna una propuesta interpolada con el intervalo de seguridad; cuando la propuesta deja de ser adecuada, el encierro vuelve a dominar. No usar podios ni medallas.

**Formulación y datos en pantalla**

Secante: `x_(n+1)=x_n−f(x_n)(x_n−x_(n−1))/(f(x_n)−f(x_(n−1)))`, sin derivada explícita. Brent: bisección, secante e interpolación cuadrática inversa con salvaguarda del intervalo `[1,2]`.

**Fidelidad**

Secante no requiere `f'` explícita. Brent para raíces combina bisección, secante e interpolación cuadrática inversa bajo salvaguardas. No confundirlo con el Brent acotado de minimización de V005.

## Escena 8 — Contar pasos no es contar todo el trabajo

**Narración**

Comparemos una ejecución concreta con una tolerancia de una diezmilmillonésima. Bisección necesitó treinta y cuatro iteraciones y treinta y seis evaluaciones de la función. El punto fijo necesitó catorce iteraciones de su regla. Brent necesitó ocho iteraciones y nueve evaluaciones; secante, también ocho y nueve. Newton necesitó cinco iteraciones, pero evaluó tanto la función como su derivada, diez llamadas en total.

Esos conteos no son un ranking universal. Cambian con el punto inicial, la tolerancia, la función y la implementación. Además, una evaluación de la derivada puede costar más que una evaluación de la función. Elegir un método exige considerar la información disponible y el tipo de garantía que necesitamos.

**Dirección visual**

Tabla comparativa minimalista: bisección 34 iteraciones / 36 llamadas a f; punto fijo 14 iteraciones de g (no comparar su coste interno directamente con las llamadas a f); Brent 8 / 9; secante 8 / 9; Newton 5 iteraciones / 10 evaluaciones combinadas de f y f'. Separar visualmente `f`, `g` y `f'`. Mantener la tolerancia en el encabezado y poner «una ejecución; no ranking universal» como rótulo.

**Formulación y datos en pantalla**

Tolerancia `xtol=10⁻¹⁰`. Bisección 34 iteraciones / 36 llamadas a `f`; punto fijo 14 iteraciones de `g`; Brent 8 / 9; secante 8 / 9; Newton 5 iteraciones / 10 evaluaciones de `f` y `f'`. Rótulo «una ejecución; no ranking universal».

**Fidelidad**

Resultados de `scipy.optimize.root_scalar` para `f=x³−x−1`, bracket `(1,2)`, `x0=1`, `x1=2`, `x0=1.5`, `xtol=1e-10`, SciPy 1.17.0 del entorno de verificación (conteos idénticos en SciPy 1.18.1): bisección 34 iteraciones/36 llamadas; Brent 8/9; secante 8/9; Newton 5/10 (incluye evaluaciones de función y derivada). Las cifras no son propiedades universales de los métodos.

Las 14 iteraciones del punto fijo provienen del script de verificación, no de un cuaderno.

## Escena 9 — La raíz no explica por sí sola el problema

**Narración**

La iteración de Herón del episodio anterior era Newton aplicado a x al cuadrado menos dos. Aquí hemos utilizado la misma idea para una ecuación distinta y hemos visto también sus límites. La bisección ofrece un encierro; el punto fijo exige una transformación adecuada; Newton aprovecha derivadas; secante evita calcularlas; Brent combina pasos interpolados con una salvaguarda.

En el Laboratorio uno, la calibración lineal se puede invertir directamente y no necesita todos estos métodos. Eso también es una buena decisión matemática: no usar un algoritmo más complejo cuando una solución sencilla basta. Buscar un cero es encontrar una respuesta; comprender el modelo, el intervalo y el error es lo que permite confiar en ella.

**Dirección visual**

Reunir los cinco métodos como rutas distintas hacia el mismo cero. Recuperar luego la recta de calibración lineal del Laboratorio 1 y resolverla por despeje, como contraste. Terminar con la curva cúbica, el intervalo y la tolerancia visibles.

Cierre con referencia a `simulador_raices.html` (bisección y secante) y a `simulador_tangente_newton.html` (paso de Newton) como exploración posterior.

**Formulación y datos en pantalla**

Herón `x_(n+1)=0.5(x_n+2/x_n)` es Newton para `x²−2`. Calibración lineal del Laboratorio 1 resuelta por despeje: `T̂≈34.9±0.6 °C` para `V=1.30 V` (0.6 °C solo propaga la incertidumbre de lectura).

**Fidelidad**

La calibración del Laboratorio 1 es lineal; su estimación para `V=1.30 V` se reporta con precisión coherente como `34.9 ± 0.6 °C`, donde `0.6 °C` es solo la incertidumbre de lectura propagada. No afirmar que ese laboratorio requiere un solucionador no lineal. No cambiar la adscripción curricular operativa ni el ID legado.

## Notas de fidelidad y límites

### Cierre editorial

La apertura se apoya en una pregunta de computación numérica, no en un sensor que se resuelve linealmente. El cúbico es un caso matemático de referencia y no una afirmación de que carezca de solución algebraica cerrada. Los conteos son de una ejecución concreta y no forman un ranking.

### Ubicación curricular

El episodio se mantiene en la Unidad 1. La unicidad de la raíz se argumenta sin derivadas y la escena de Newton se rotula como adelanto de la Unidad 2, donde los Cuadernos 06 y 10 formalizan la derivada y la recta tangente. La tensión con el mapa general de Manim, que ubica ceros y ecuaciones no lineales en la Unidad 2, queda resuelta en ese sentido.

### Guía de pronunciación

SciPy no se pronuncia en este episodio. «Brent» se lee como apellido (brent). «Cardano» solo aparece en notas de fidelidad.

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra de la locución real; las retenciones de `hold_or_read_time` se suman en el montaje.
