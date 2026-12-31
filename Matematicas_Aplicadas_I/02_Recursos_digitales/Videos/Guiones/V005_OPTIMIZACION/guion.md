# V005 — El mejor punto: encontrar un mínimo bajo restricciones

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U2  
**ID curricular:** `VID-MAI-U2-02`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 9 — Optimización en una variable  
**Laboratorio:** Laboratorio 2 — ¿Cuándo cosechar un bosque? (aplica la misma condición de primer orden; el episodio usa un caso propio de bombeo)  
**Entregas:** Entrega 4 — Diferenciación numérica y optimización en una variable; Entrega 5 — Derivadas, aproximación y optimización  
**Simuladores:** `simulador_optimizacion_1d.html`; `simulador_seccion_dorada.html`  
**Estado:** guion de trabajo v1.6; pendiente de aprobación editorial; sin voz ni animación producidas.  
**Locución estimada:** 857 palabras; 5,91 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

El episodio plantea ajustar el caudal de una bomba para procesar un volumen fijo, equilibrando una penalización energética que crece con q y un costo temporal que disminuye con q. El episodio abre con valores concretos para que el espectador prediga dónde está el mínimo, muestra que los costos no se igualan en el óptimo, hace activa la restricción en un escenario diagnóstico y compara la solución analítica con los métodos numéricos del curso.

## Propósito didáctico

Que el estudiante formule una función objetivo en una variable, justifique su mínimo con la condición de primer orden y la convexidad, reconozca cuándo una restricción cambia la decisión y distinga la búsqueda acotada de SciPy de la sección áurea manual y del descenso por gradiente del Cuaderno 9.

## Escena 1 — Los extremos no son la respuesta

**Narración**

En un modelo sencillo de bombeo, el costo vale cincuenta coma cuatro cuando el caudal es uno. Si llevamos el caudal hasta diez, el costo baja a cuarenta y cinco. Parece que cuanto más aumentamos el caudal, mejor.

Pero probemos el punto medio del intervalo: cinco coma cinco. El costo cae hasta aproximadamente veintiuno coma diecinueve. Y todavía puede bajar un poco más. Antes de conocer la fórmula, haz una predicción: ¿el mínimo estará en el centro, en un extremo o en otro punto del intervalo?

**Dirección visual**

Mostrar un eje de caudal de 1 a 10. Colocar los valores de costo en q=1, q=5.5 y q=10, pero mantener oculta la curva continua. El punto medio aparece como sorpresa intermedia, no como respuesta final. Pausa visual antes de la pregunta.

**Formulación y datos en pantalla**

`J(q)=0.4q²+50/q`: `J(1)=50.4`, `J(5.5)≈21.19`, `J(10)=45`, con la curva todavía oculta.

**Fidelidad**

Valores del modelo `J(q)=0.4q²+50/q`: `J(1)=50.4`, `J(5.5)=21.190909…`, `J(10)=45`. Modelo ilustrativo del episodio, no mediciones de una instalación real.

## Escena 2 — Dos efectos que compiten

**Narración**

El contexto es una planta que debe procesar un volumen fijo de fluido. Si la bomba aumenta el caudal, el componente energético del modelo crece. Si el caudal es demasiado bajo, el tiempo de operación se alarga y el segundo componente del costo aumenta.

El problema no consiste en elegir el caudal más grande ni el más pequeño. Consiste en minimizar la suma de dos efectos que cambian en sentidos opuestos, dentro de un intervalo admisible.

**Dirección visual**

Un esquema 2D claro: una bomba abstracta alimenta un volumen fijo. Un control q gobierna dos indicadores acoplados: penalización creciente de consumo y penalización decreciente de tiempo. No usar una instalación 3D decorativa ni sugerir datos medidos.

**Formulación y datos en pantalla**

Volumen fijo; un control `q` gobierna dos indicadores: penalización energética creciente y penalización de tiempo decreciente. Rótulo «modelo idealizado».

**Fidelidad**

El caso de bombeo es propio del episodio y no corresponde a ningún laboratorio vigente. El modelo es simplificado y requiere calibración antes de usarse en una planta real.

## Escena 3 — La función reúne los dos costos

**Narración**

El modelo representa esos componentes mediante una función objetivo: a por q al cuadrado, más b dividido entre q. El primer término aumenta cuando crece el caudal; el segundo disminuye. Para el caso de referencia, a vale cero coma cuatro, b vale cincuenta y el caudal se mantiene entre uno y diez.

Al sumar ambas curvas aparece un valle. El valor mínimo no se obtiene igualando los dos costos. Se obtiene cuando el costo total deja de disminuir y empieza a aumentar.

**Dirección visual**

Construir por separado `a q²` y `b/q`, luego sumar punto a punto. Mantener las dos curvas componentes y la suma en la misma composición con leyendas claras; no interpretar los términos como unidades físicas distintas no especificadas.

**Formulación y datos en pantalla**

`J(q;a,b)=a q²+b/q`, `a,b>0`, `q∈[1,10]`; caso base `a=0.4`, `b=50`. Curvas `a q²`, `b/q` y su suma con leyendas.

**Fidelidad**

`J(q;a,b)=a q²+b/q`, `a,b>0`, `q∈[1,10]`. Caso base `a=.4`, `b=50`. Las unidades de q y J no están declaradas y no deben inventarse.

## Escena 4 — En el mínimo se equilibran las pendientes

**Narración**

En un mínimo interior suave, la pendiente de la función total es cero. Derivamos cada término: el primero aporta una pendiente que crece con q; el segundo, una pendiente negativa cuya magnitud disminuye a medida que q aumenta.

En el punto óptimo, esas pendientes se compensan. Eso no significa que los dos costos tengan el mismo valor. De hecho, en el mínimo del caso base, el primer componente vale cerca de seis coma treinta y el segundo cerca de doce coma sesenta: están en proporción uno a dos. Lo que se iguala son sus efectos marginales sobre el costo total.

**Dirección visual**

Mostrar las tangentes de las dos componentes: una positiva y otra negativa. En `q*`, sus pendientes se cancelan en la suma. Después, mostrar los valores de las dos componentes con una proporción visual 1:2, dejando claro que la igualdad ocurre en las pendientes, no en las alturas.

Contraste verificado: en `q=5` los dos componentes valen lo mismo (`0.4·25=10` y `50/5=10`), pero `J(5)=20>J(q*)≈18.90`; igualar costos no da el mínimo.

**Formulación y datos en pantalla**

`J'(q)=2aq−b/q²`; en `q*`, `2aq*=b/q*²`. Componentes en `q*`: `a q*²≈6.30` y `b/q*≈12.60` (proporción 1:2). Contraste: `J(5)=20` con componentes iguales.

**Fidelidad**

`J'(q)=2aq−b/q²`; en `q*=(b/(2a))^(1/3)`, `2aq=b/q²`. Con `a=.4`, `b=50`: `a q*²≈6.2996` y `b/q*≈12.5992`. No usar «los dos costos se igualan».

En `q=5`, componentes iguales (10 y 10) y `J(5)=20>18.8988`: la igualdad de costos no localiza el mínimo.

## Escena 5 — ¿Cómo sabemos que es el mínimo global?

**Narración**

Resolver la derivada igual a cero nos da un candidato: la raíz cúbica de b dividido entre dos a. Pero una pendiente nula también puede aparecer en otros tipos de puntos críticos. Necesitamos justificar la forma de la función.

La segunda derivada es dos a más dos b dividido entre q al cubo. Como los parámetros y el caudal son positivos, la curvatura también es positiva en todo el dominio. La función es estrictamente convexa y el candidato interior es su único mínimo. En un intervalo restringido, además debemos revisar si el candidato está dentro y comparar con las fronteras cuando corresponda.

**Dirección visual**

Una línea tangente cambia de inclinación de negativa a cero y después positiva. La curvatura se mantiene positiva en el intervalo. Mostrar el candidato interior y los dos extremos, sin afirmar que la convexidad elimina la necesidad de comprobar la restricción.

**Formulación y datos en pantalla**

`q*=(b/(2a))^(1/3)`; `J''(q)=2a+2b/q³>0` para `q>0`; `q*≈3.9685`, `J(q*)≈18.8988`; extremos `J(1)=50.4`, `J(10)=45`.

**Fidelidad**

`J''(q)=2a+2b/q³>0` para q>0. La convexidad estricta justifica unicidad del mínimo interior. La solución restringida también debe considerar los extremos si el punto libre cae fuera del intervalo.

## Escena 6 — Cuando la restricción sí cambia la decisión

**Narración**

En el caso base, el mínimo sin restricciones cae dentro del intervalo de uno a diez. Por eso la frontera no cambia la respuesta. Pero las restricciones importan cuando los parámetros cambian.

Hagamos una prueba de sensibilidad más exigente, identificada como un escenario diagnóstico y no como el valor del caso base. Si elevamos b a novecientos, el mínimo libre se desplaza hasta aproximadamente diez coma cuatro. Ese caudal está fuera del intervalo permitido. La decisión admisible queda entonces pegada al límite superior: q igual a diez.

La restricción no es una línea decorativa en la gráfica. Puede cambiar cuál es la mejor decisión permitida.

**Dirección visual**

Mantener fijo el intervalo `[1,10]` y aumentar b. La curva se desplaza hasta que su mínimo libre cruza el borde q=10; el marcador restringido queda anclado en ese extremo. Etiqueta persistente «escenario diagnóstico; b=900 fuera del caso base». Mostrar `q*_libre≈10.4004` y `q*_restr=10`.

**Formulación y datos en pantalla**

`b=900` (escenario diagnóstico): `q*_libre=(900/0.8)^(1/3)≈10.4004` fuera de `[1,10]`; mínimo restringido en `q=10`, `J(10)=130`.

**Fidelidad**

Con `a=.4`, `b=900`, `q*_libre=(900/.8)^(1/3)≈10.4004`; el mínimo en `[1,10]` se encuentra en q=10 y `J(10)=130`. Este escenario amplía deliberadamente el parámetro fuera del caso base para demostrar la función de la restricción; no presentarlo como dato real ni como rango del control interactivo.

## Escena 7 — La búsqueda numérica y sus hipótesis

**Narración**

En el caso base, la solución analítica da un caudal cercano a tres coma nueve seis ocho cinco y un costo mínimo de dieciocho coma ocho nueve ocho ocho. Una búsqueda numérica acotada obtiene prácticamente el mismo resultado. La rutina acotada de SciPy, la biblioteca de cálculo científico de Python, conserva un intervalo de búsqueda y combina pasos de sección áurea con interpolación parabólica cuando esta es segura. No es el código manual de sección áurea que construye el cuaderno: comparte la reducción del intervalo, pero añade propuestas parabólicas.

El Cuaderno catorce también estudia sección áurea de forma explícita y descenso por gradiente, que utiliza la pendiente y necesita un tamaño de paso apropiado. Son estrategias distintas, útiles bajo hipótesis diferentes.

**Dirección visual**

Comparar tres piezas claramente separadas: candidato analítico; método acotado de SciPy; métodos conceptuales del cuaderno (sección áurea y descenso por gradiente). En descenso por gradiente, mostrar el tamaño de paso: demasiado pequeño avanza lentamente; demasiado grande puede oscilar o divergir. No llamar sección áurea al solver `bounded`.

**Formulación y datos en pantalla**

`q*=3.9685026299`, `J(q*)≈18.8988157484`. SciPy: `minimize_scalar(..., method="bounded")`. Cuaderno 9: sección áurea manual y descenso por gradiente.

**Fidelidad**

`q*=3.9685026299`, `J(q*)≈18.8988157484`, `J(1)=50.4`, `J(10)=45`. La comprobación numérica usa `minimize_scalar(..., method="bounded")`. En SciPy 1.17.0, la implementación acotada combina pasos de sección áurea con interpolación parabólica. El Cuaderno 9 presenta además una implementación didáctica manual de sección áurea y descenso por gradiente en una cuadrática. No identificar las dos implementaciones como si fueran el mismo código.

## Escena 8 — Un tamaño de paso también es una decisión

**Narración**

El descenso por gradiente repite una regla: avanzar en dirección opuesta a la pendiente y multiplicar esa dirección por un tamaño de paso. Si el paso es pequeño, cada movimiento puede ser seguro pero lento. Si es demasiado grande, la iteración puede saltar al otro lado del mínimo y alejarse.

En una función cuadrática sencilla, el comportamiento se puede describir con un factor de multiplicación. El Cuaderno catorce muestra precisamente que el mismo método puede converger, oscilar o divergir según el tamaño de paso. El algoritmo no funciona separado de sus parámetros.

**Dirección visual**

Usar el ejemplo cuadrático del Cuaderno 9, con coeficiente `c` —no `a`, para no confundirlo con el parámetro del costo— y mostrar tres trayectorias: paso pequeño, paso cercano al límite estable y paso excesivo. Fórmula visible `x_(k+1)=(1−αc)x_k`.

**Formulación y datos en pantalla**

`F(x)=0.5 c x²`, `x_(k+1)=(1−αc)x_k`. Tres trayectorias: `α` pequeño (monótona), `α` cercano a `2/c` pero estable (alterna y decrece) y `α>2/c` (diverge).

**Fidelidad**

En `F(x)=0.5 c x²`, `c>0`, el factor es `1−αc`: converge monótonamente si `0<α<1/c`, en un paso si `α=1/c` y alternando de signo con amplitud decreciente si `1/c<α<2/c`; oscila sin converger si `α=2/c` y diverge si `α>2/c` (con `x₀≠0`). Es el ejemplo cuadrático del cuaderno, no el solver utilizado en Lab2.

## Escena 9 — El óptimo es una respuesta condicionada por el modelo

**Narración**

Ya sabemos por qué el costo baja, dónde se detiene y qué ocurre cuando las restricciones cambian. Pero el resultado sigue siendo el mínimo de una función idealizada, con parámetros y límites específicos.

En el episodio de derivadas vimos que la pendiente permite saber hacia dónde cambia una cantidad. Aquí usamos esa misma información para decidir dónde deja de ser conveniente aumentar el caudal. Una solución matemática puede orientar una decisión; antes de llevarla a una planta real, habría que calibrar los parámetros y comprobar que las restricciones representan condiciones seguras.

**Dirección visual**

Reunir modelo, derivada, curvatura y frontera en una composición limpia. La curva de costo se transforma brevemente en la señal de pendiente de V000 y regresa al mínimo de q. Terminar con la pregunta «¿qué representa realmente cada parámetro?» para abrir la transferencia al Laboratorio 2, donde la misma condición de primer orden decide la edad de cosecha de un bosque.

**Formulación y datos en pantalla**

Modelo, derivada, curvatura y frontera en una composición; rótulo «modelo ilustrativo; requiere calibración»; pregunta «¿qué representa realmente cada parámetro?».

**Fidelidad**

No convertir el óptimo del modelo en recomendación industrial. Mantener visible «modelo ilustrativo; requiere calibración».

## Notas de fidelidad y límites

### Cierre editorial

El bombeo de volumen fijo es un caso propio del episodio; el Laboratorio 2 vigente trata la edad de cosecha de un bosque. El escenario `b=900` se introduce exclusivamente como prueba diagnóstica de restricción y se rotula como externo al caso base. No hay animación ni producción audiovisual en esta fase.

### Guía de pronunciación

SciPy: «sai-pai». La narración la glosa como la biblioteca de cálculo científico de Python.

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra de la locución real; las retenciones de `hold_or_read_time` se suman en el montaje.
