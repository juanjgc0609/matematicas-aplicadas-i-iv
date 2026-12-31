# V001 — La integral: sumar lo que cambia

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U3  
**ID curricular:** `VID-MAI-U1-04` (identificador legado)  
**Resultado de aprendizaje:** RA4  
**Cuadernos:** Cuaderno 10 — La integral definida y el teorema fundamental del cálculo; Cuaderno 11 — Cuadratura numérica  
**Laboratorio:** Laboratorio 3 — Acumulación, cuadratura y simulación de un proceso de enfriamiento  
**Entregas:** Entrega 6 — Cuadratura, calibración y problemas de valor inicial; Entrega 7 — Integración y modelos con condición inicial  
**Simuladores:** `simulador_sumas_riemann.html`; `simulador_cuadratura_comparada.html`; `simulador_integral_definida.html`  
**Estado:** corte final aprobado (`V001_final_1080p30.mp4`); narración de las escenas 1 a 8 conservada; escena 9 actualizada al Laboratorio 3, pendiente de grabación de voz y sincronía.  
**Locución estimada:** 803 palabras; 5,54 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

Si solo medimos una tasa cambiante, ¿cómo reconstruimos el total y cómo sabemos si la aproximación basta? El episodio parte de un viaje con velocidad variable, construye las sumas izquierda y derecha, nombra la integral definida como su límite y la aplica a potencia y energía, caudal y volumen, y una población con tasa no monótona, para cerrar con el Laboratorio 3.

## Propósito didáctico

Que el estudiante construya la integral definida como límite de sumas de rectángulos, la interprete como acumulación de una tasa con unidades y condición inicial, y reconozca que la calidad de una cuadratura depende de la forma de la curva y de dónde se mide.

## Escena 1 — Un viaje sencillo… hasta que la velocidad cambia

**Narración**

Un auto mantiene cuarenta kilómetros por hora durante dos horas. En una gráfica de velocidad contra tiempo, eso es una línea horizontal. El área debajo forma un rectángulo: cuarenta por dos, ochenta kilómetros. Fácil. Pero ¿qué pasa si la gráfica se curva y la velocidad cambia durante el viaje? Un solo rectángulo ya no representa bien todo el recorrido. ¿Cómo sumamos lo que queda bajo esa curva?

**Dirección visual**

Auto en carretera; el reloj avanza dos horas; se dibuja la recta horizontal v=40 y un límite móvil llena el área gradualmente mientras avanza el odómetro. Al final, el rectángulo se curva cuando la velocidad empieza a cambiar.

**Formulación y datos en pantalla**

$$
40\,\frac{\mathrm{km}}{\mathrm h}\times2\,\mathrm h=80\,\mathrm{km}
$$

**Fidelidad**

Velocidad constante de 40 km/h durante 2 h: el área del rectángulo es la distancia, 80 km. No sombrear todavía el área bajo una curva variable.

## Escena 2 — Una tasa y lo que se acumula

**Narración**

Esa pregunta abre la Unidad tres de Matemáticas Aplicadas. En la red, la potencia se acumula como energía; en un tanque, el caudal como volumen. Volvamos al auto: su velocidad pasa de veinte a cuarenta kilómetros por hora, según el modelo veinte más cinco por el tiempo al cuadrado. Si mantuviera veinte todo el viaje, recorrería cuarenta kilómetros; a cuarenta, ochenta. ¿El recorrido real queda más cerca de cuál?

**Dirección visual**

Montaje de ejemplos representativos antes de explicar rectángulos: medidor eléctrico (kW a kWh), tanque (m³/h a volumen), velocímetro, bomba de dosificación y población; junto a cada tasa aparece el totalizador desconocido y los instrumentos se transforman entre sí. Vuelve el auto con la curva creciente y dos estimaciones constantes como franjas horizontales. Pausa de predicción de 3 s tras «¿El recorrido real queda más cerca de cuál?». No mostrar integral ni área sombreada antes de construir rectángulos.

**Formulación y datos en pantalla**

`v(t)=20+5t²` km/h, `0≤t≤2` h; estimaciones constantes `20×2=40 km` y `40×2=80 km`.

**Fidelidad**

El modelo `v(t)=20+5t²` pasa de 20 a 40 km/h; como es creciente, las dos estimaciones constantes quedan por debajo y por encima del recorrido. La mención de la Unidad tres corresponde a la ubicación vigente del episodio.

## Escena 3 — Partir el tiempo para estimar

**Narración**

Dividamos las dos horas en cuatro tramos iguales: media hora cada uno. En cada tramo usamos una lectura de velocidad, como si fuera constante. Así aproximamos la curva con rectángulos: tiempo por velocidad. El primero recorre diez kilómetros. Las lecturas del comienzo suman cuarenta y ocho coma setenta y cinco; las del final, cincuenta y ocho coma setenta y cinco. Son dos estimaciones del mismo viaje. Como la curva crece, una deja huecos y la otra se pasa. ¿Cómo acercamos ambas?

**Dirección visual**

La regla temporal se divide en cuatro mitades de hora; los cortes se pliegan a la gráfica y los rectángulos izquierdos (azul) y derechos (naranja) se construyen uno por uno. Se resaltan faltantes y sobrantes. Pausa de 2 s antes de revelar las sumas; la pregunta final transforma las alturas a los puntos medios.

**Formulación y datos en pantalla**

$$
\Delta t=0.5\,\mathrm h;\quad20\,\frac{\mathrm{km}}{\mathrm h}\times0.5\,\mathrm h=10\,\mathrm{km}
$$

Suma izquierda `L₄=48.75 km`; suma derecha `R₄=58.75 km`; punto medio `M₄=53.125 km` (solo en pantalla).

**Fidelidad**

Con `n=4` y `v(t)=20+5t²`: izquierda 48.75 km, derecha 58.75 km y punto medio 53.125 km. El punto medio no se narra.

## Escena 4 — Hacer más pequeños los tramos

**Narración**

Con cuatro tramos, la brecha es diez kilómetros. Los excesos de la derecha se apilan en una columna: media hora por veinte kilómetros por hora. Si dividimos cada tramo por la mitad, la brecha también se divide: de diez a cinco, y luego a dos coma cinco. Si la tasa sube y baja, izquierda y derecha ya no garantizan quedar a cada lado del total.

**Dirección visual**

Las franjas de diferencia entre la suma derecha y la izquierda se apilan en una columna de ancho 0.5 h y altura 20 km/h; la columna adelgaza al duplicar n de 4 a 8, 16 y 32 mientras una recta numérica estrecha el rango del total.

**Formulación y datos en pantalla**

$$
R_n-L_n=\Delta t\,[v(2)-v(0)]
$$

Brechas: 10 km (n=4), 5 km (n=8), 2.5 km (n=16), 1.25 km (n=32).

**Fidelidad**

La cota `R_n−L_n=Δt[v(2)−v(0)]` vale porque `v` es monótona; no presentarla como regla universal para curvas que suben y bajan, como advierte la propia narración.

## Escena 5 — Ahora sí: la integral definida

**Narración**

En cada tramo multiplicamos una velocidad representativa por su ancho y sumamos. ¿Qué pasa cuando los tramos se vuelven diminutos? Las sumas se acercan a un mismo valor. Ese límite se llama integral definida. El símbolo resume el proceso: partir, aproximar y acumular. Mira avanzar el extremo final: el área bajo la curva crece con el recorrido. Kilómetros por hora por horas dan kilómetros. Entre cero y dos horas, el modelo da cincuenta y tres y un tercio kilómetros.

**Dirección visual**

Pausa de predicción de ~2 s tras «¿Qué pasa cuando los tramos se vuelven diminutos?». La sigma se transforma en el símbolo integral; el eje muestra 0 y el límite móvil b recorre hasta b=2 mientras el área crece junto con la distancia D(b). El valor exacto aparece al terminar, con una sola unidad visible.

**Formulación y datos en pantalla**

$$
\int_0^2v(t)\,dt=\lim_{n\to\infty}\sum_{i=1}^{n}v(\xi_i)\,\Delta t
$$

Valor exacto `160/3≈53.333 km`; unidades: km/h por h da km.

**Fidelidad**

`∫₀²(20+5t²)dt=160/3≈53.33 km`. Se habla de distancia, no de desplazamiento. La palabra integral se oye cuando Σ se transforma en ∫.

## Escena 6 — Potencia y energía

**Narración**

En la red, la potencia indica qué tan rápido se consume energía; el medidor acumula el total. En este modelo, pasa de cuarenta a setenta kilovatios entre las seis y el mediodía. Con seis intervalos de una hora, las sumas izquierda y derecha dan unos trescientos treinta y nueve y trescientos sesenta y nueve kilovatios-hora; el incremento exacto es cerca de trescientos cincuenta y cinco. Con veintiséis intervalos, el error baja del uno por ciento, a costa de más lecturas. ¿Cuántas bastan? El trapecio conecta dos lecturas con una recta; si el ancho cambia, cada tramo usa el suyo. Simpson ajusta una parábola a tres lecturas igualmente espaciadas. En esta curva suave y cuadrática, recupera el valor exacto. Ahora Simpson compuesto divide el intervalo en más tramos y ajusta una parábola por cada tres puntos. Mira cómo siguen la curva. Cambiemos a una señal con un pico estrecho entre lecturas: una parábola amplia puede pasarlo por alto. Al pasar de seis a doce intervalos, añadimos muestras y seguimos mejor el pico. No significa que Simpson falle: cualquier método depende de dónde medimos. Con picos o ruido, verifica si hay datos suficientes.

**Dirección visual**

La curva se transforma en edificio y medidor; rotular «modelo ilustrativo». Cada intervalo aporta energía al totalizador y n aumenta hasta que el error baja del 1 %. Mostrar explícitamente `P(s)` antes de afirmar que la curva es cuadrática. En Simpson simple, destacar las tres lecturas s=0, 3 y 6 y evaluar la fórmula; en Simpson compuesto, mostrar la partición uniforme y el ajuste parabólico por grupos de tres puntos. Después, una señal ilustrativa con un pico estrecho entre lecturas muestra que una parábola amplia puede pasarlo por alto y que doce intervalos lo siguen mejor que seis.

**Formulación y datos en pantalla**

`P(s)=40+5s+(41/60)s(6−s)` kW, `0≤s≤6` (s=t−6, horas desde las 6:00). `n=6`: izquierda 338.9 kWh y derecha 368.9 kWh; exacto 354.6 kWh; con `n=26`, error menor al 1 %. Simpson simple: `(6/6)[P(0)+4P(3)+P(6)]=354.6 kWh`, con `P(0)=40`, `P(3)=61.15` y `P(6)=70` kW.

$$
\Delta E=\int_a^bP(t)\,dt;\quad\mathrm{kW}\cdot\mathrm h=\mathrm{kWh}
$$

**Fidelidad**

Modelo ilustrativo recuperado del código Manim del máster, no medición real. Como `P` es cuadrática, Simpson simple con tres lecturas igualmente espaciadas es exacto. Con `n=26`, los errores relativos son 0.986 % (izquierda) y 0.966 % (derecha), ambos por debajo del 1 % por poco. La señal con pico estrecho es ilustrativa.

## Escena 7 — Caudal y volumen inicial

**Narración**

Mira el tanque. Durante seis horas, el caudal baja de catorce a ocho coma ocho metros cúbicos por hora, pero sigue positivo: el agua aún entra, cada vez más despacio. Este modelo añade unos sesenta y cuatro metros cúbicos. Si empezamos con cincuenta, termina cerca de ciento catorce; si empezamos con veinte, cerca de ochenta y cuatro. La misma cantidad se suma a cada condición inicial.

**Dirección visual**

Tres tanques muestran niveles iniciales y reciben el mismo incremento. La curva de caudal, positiva y decreciente, acumula un área verde con el rótulo ΔV≈63.6 m³ vinculada a un tanque cuyo nivel sigue subiendo. Marcar V₀=50 m³ y V(6)=113.6 m³; indicar que la suma izquierda supera a la derecha porque q decrece. Etiquetar como modelo ilustrativo con unidades y dominio de 0 a 6 h.

**Formulación y datos en pantalla**

`q(t)=14−(6583/3885)t+(554/3885)t²−t⁴/7770` m³/h, `0≤t≤6`; `q(0)=14`, `q(6)=8.8`; `ΔV≈63.6 m³`; niveles finales 83.6, 113.6 y 143.6 m³ para `V₀=20, 50, 80`.

$$
V(6)=V_0+\int_0^6q(t)\,dt
$$

**Fidelidad**

Modelo ilustrativo del código Manim. Con seis intervalos, `L₆=66.3 m³` y `R₆=61.1 m³` son incrementos de volumen; 116.3 y 111.1 m³ son niveles finales aproximados para `V₀=50`, no incrementos.

## Escena 8 — Una tasa que primero sube y luego baja

**Narración**

Pensemos en una población cuya tasa de crecimiento primero sube y luego baja. En ocho años, con seis intervalos de un año y cuatro meses, las sumas izquierda y derecha dan cerca de ciento dos y ciento siete individuos. El cambio exacto del modelo es alrededor de ciento nueve; ambas quedaron por debajo porque el pico ocurrió entre lecturas. ¿Cómo pudo pasar? En una curva que sube y baja, ninguna suma garantiza quedar a cada lado. Si empezamos con doscientos cincuenta individuos, terminamos cerca de trescientos cincuenta y nueve.

**Dirección visual**

La curva de tasa crece y cae; huecos y excesos se rayan. Pausa de predicción de ~2 s tras «ambas quedaron por debajo porque el pico ocurrió entre lecturas». Una recta numérica amplia compara L₆≈101.5, R₆≈107.4 y el exacto ≈109; marcar t=0 y t=8 y sumar a N₀=250 para llegar a N(8)≈359.

**Formulación y datos en pantalla**

`r(t)=30t e^(−t/2)` individuos/año, `0≤t≤8`; seis intervalos de 4/3 de año: `L₆≈101.5`, `R₆≈107.4`; exacto ≈109.0; `N(8)=250+109≈359`.

**Fidelidad**

Modelo sintético de la escena Manim del máster. Ambas sumas quedan por debajo del valor exacto: refutar explícitamente la idea de que izquierda y derecha siempre encierran el total.

## Escena 9 — Del modelo al Laboratorio 3

**Narración**

Electricidad, agua, movimiento y población: tasas distintas, una estructura común. La cantidad final es la inicial más lo acumulado. En el Laboratorio tres usarás esta idea para dimensionar un tanque de agua lluvia. Un pluviógrafo registra la intensidad de una tormenta en instantes irregulares; con la regla del trapecio calcularás cuánta agua entra. Una prueba de vaciado te dirá cuánta sale por el goteo. Y como durante la tormenta el agua entra y sale al mismo tiempo, simularás el nivel con el método de Euler para encontrar el tanque más pequeño que no se desborda. No basta con obtener una curva: justificarás cada cifra que recomiendes.

**Dirección visual**

Resumir electricidad, tanque y población como ejemplos de acumulación. Tarjeta del Laboratorio 3 en tres momentos: un hietograma con puntos de registro no equiespaciados y trapecios de distinto ancho bajo la curva (entrada); un tanque cilíndrico que se vacía por un orificio, con el nivel bajando cada vez más despacio (salida); y un nivel simulado con pasos de Euler para tres tanques de distinta base, con una línea horizontal en la altura del tanque, de modo que el más pequeño la cruza y desborda. Sin valores numéricos del laboratorio. Cierre visual: MEDIMOS → PARTIMOS → SUMAMOS → DECIDIMOS.

**Formulación y datos en pantalla**

$$
Q(b)=Q(a)+\int_a^br(t)\,dt;\quad Q_0=Q(a)
$$

Laboratorio 3: volumen de entrada $\int Q(t)\,dt$ por trapecio en malla irregular; salida por Torricelli, $A_0h'=-c\sqrt h$; nivel durante la tormenta $A\,h'=Q(t)-c\sqrt h$ con Euler.

**Fidelidad**

Describir solo actividades que el Laboratorio 3 contiene. No mostrar el área mínima ni el coeficiente del goteo, que son resultados del laboratorio. La voz, la sincronía y la animación de la tarjeta del laboratorio deben regenerarse antes de un nuevo corte; duración de voz de unos 45 s.

## Notas de fidelidad y límites

### Narración conservada

La narración de las escenas 1 a 8 coincide palabra por palabra con `narracion_aprobada_por_escena.md` del paquete fuente, extraída de `voz_textos_revision.json`; las dos marcas de pausa que contenía se trasladaron a **Dirección visual** como pausas de predicción. La escena 9 describe el Laboratorio 3 vigente: su audio y su sincronía anteriores ya no corresponden y deben regenerarse antes de un nuevo corte. El antiguo guion divergente se conserva en el paquete fuente como `guion_borrador_pre_master_no_vigente.md` y no debe utilizarse para grabar.

### Identificador legado

`VID-MAI-U1-04` es un identificador legado que no coincide con la Unidad 3 en la que se ubica el episodio («Esa pregunta abre la Unidad tres»). Se conserva hasta una migración coordinada de catálogos y enlaces.

### Voz y convenciones visuales

Voz: Andrés (Fish Audio), estilo curioso, interpretativo, expresivo y claro, enérgico sin correr ni susurrar; sin subtítulos ni presentador. Suma izquierda en azul y derecha en naranja; el totalizador recibe franjas de la tasa. En pantalla el decimal se escribe con punto; la voz lee coma.

### Modelos documentados

Las curvas de potencia, caudal y población son modelos ilustrativos explícitos del código Manim del máster (detallados en `ficha.md`), no datos normativos del syllabus. Las gráficas y los cálculos deben regenerarse a partir de esas funciones.

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra; el máster aprobado dura 6:01 (361.2 s) e incluye pausas.
