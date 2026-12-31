# V000 — Cuando la frecuencia cambia demasiado rápido

**Curso:** Matemáticas Aplicadas I  
**Unidad:** U2  
**ID curricular:** `VID-MAI-U2-01`  
**Resultado de aprendizaje:** RA3  
**Cuadernos:** Cuaderno 06 — La derivada; Cuaderno 8 — Diferenciación numérica  
**Laboratorio:** Laboratorio 2 — ¿Cuándo cosechar un bosque? (transferencia en la escena 9)  
**Entregas:** Entrega 4 — Diferenciación numérica y optimización en una variable; Entrega 5 — Derivadas, aproximación y optimización  
**Simuladores:** `simulador_derivada.html`; `simulador_diferencias_finitas.html`  
**Estado:** episodio de referencia con corte final registrado (`V000_final_1080p30.mp4`); narración de las escenas 1 a 7 conservada; cierre (escenas 8 y 9) actualizado al Laboratorio 2, pendiente de grabación de voz y sincronía.  
**Locución estimada:** 992 palabras; 6,84 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo puede una red eléctrica reaccionar no solo a cuánto vale la frecuencia, sino a la rapidez con que está cambiando? El episodio sigue la perturbación británica del 9 de agosto de 2019 para distinguir valor y tasa de cambio. La derivada aparece cuando la secante entre mediciones se convierte en una pendiente instantánea; RoCoF ofrece el caso físico de una tasa, mientras LFDD responde a un umbral de frecuencia. El cierre conecta la lectura de pendientes con la función de costo del Laboratorio 2 y prepara V005.

## Propósito didáctico

Que el estudiante distinga el valor de una señal de su tasa de cambio, construya la derivada como límite de pendientes de secantes, reconozca los límites de estimarla con datos muestreados y ruidosos, y use el signo de la derivada para leer cómo cambia un costo.

## Escena 1 — La red no espera a que el valor llegue al límite

**Narración**

A las cuatro y cincuenta y dos de la tarde del nueve de agosto de dos mil diecinueve, un rayo provocó una falla breve en una línea de transmisión de Gran Bretaña. La línea se protegió y la falla se despejó en milisegundos. Sin embargo, casi al mismo tiempo, varias fuentes de generación dejaron de aportar energía y la frecuencia comenzó a caer.

Lo decisivo no fue únicamente el valor que marcaba el medidor. También importaba qué tan rápido cambiaba. ¿Cómo puede una protección distinguir una caída moderada de una caída demasiado rápida? Para responder, necesitamos una idea del cálculo: la pendiente.

**Dirección visual**

Abrir con una secuencia contenida: reloj 16:52:33, relámpago, esquema de línea que se despeja y medidor de frecuencia que empieza a descender. No reconstruir una sala de control real ni atribuir a una sola protección todos los disparos. La pregunta aparece antes de revelar la palabra «derivada».

**Formulación y datos en pantalla**

16:52:33 BST; despeje de falla ≈80 ms.

**Fidelidad**

Ofgem sitúa el rayo a las 16:52:33 y el despeje de la falla en aproximadamente 80 ms. La apertura no debe sugerir que la línea quedó fuera de servicio de forma prolongada.

## Escena 2 — Un valor y una rapidez cuentan historias distintas

**Narración**

Una frecuencia puede estar por debajo de su valor habitual y, aun así, estar recuperándose. También puede estar cerca de lo normal y caer con una rapidez preocupante. El número que muestra el medidor responde ¿cuánto vale ahora? La tasa de cambio responde otra pregunta: ¿qué tan rápido se está moviendo ese valor?

La frecuencia se mide en hercios. Su tasa de cambio se mide en hercios por segundo. No son dos formas de escribir la misma cantidad: una describe un estado; la otra, cómo evoluciona ese estado.

**Dirección visual**

Dos paneles sincronizados: a la izquierda, un valor instantáneo que se mantiene fijo; a la derecha, dos señales que pasan por el mismo valor pero tienen pendientes diferentes. La cámara debe detenerse en la diferencia entre altura e inclinación, no en decoraciones de la red.

**Formulación y datos en pantalla**

Hz frente a Hz/s.

**Fidelidad**

No comparar Hz y Hz/s como magnitudes intercambiables. Mantener unidades visibles en todos los rótulos.

## Escena 3 — De una secante a la derivada

**Narración**

Un instrumento no observa una señal en todos los instantes posibles. Registra muestras. Si tomamos dos lecturas, podemos calcular cuánto cambió la frecuencia y dividirlo por el tiempo transcurrido. Esa razón es la pendiente de una secante.

Al acercar los instantes de medición, la secante puede aproximarse a la tangente de la curva. Cuando existe el límite correspondiente, obtenemos la derivada: la tasa de cambio instantánea.

Un relé real no recibe una derivada escrita en una pizarra. Trabaja con señales medidas, procesamiento, filtros y lógica de protección. La diferencia finita nos ayuda a comprender la idea, pero no pretende describir por completo el algoritmo de cada dispositivo.

**Dirección visual**

Mostrar una señal con dos muestras, construir la secante y reducir el intervalo. La pendiente se transforma hacia la tangente. Después, recuperar la señal muestreada y el cociente discreto para recordar que una medición real trabaja con muestras y ventanas finitas.

**Formulación y datos en pantalla**

Cociente discreto `Δf/Δt` entre dos muestras y su límite:

$$
f'(t)=\lim_{h\to0}\frac{f(t+h)-f(t)}{h}
$$

**Fidelidad**

Usar la definición de derivada solo bajo las condiciones de existencia del límite. La forma discreta `Δf/Δt` es una aproximación didáctica; no afirmar que todos los relés usan solo dos muestras.

## Escena 4 — La primera perturbación y el umbral de RoCoF

**Narración**

En el evento británico, la primera pérdida no tuvo una sola causa. Unos ciento cincuenta megavatios de generación distribuida dejaron de aportar potencia tras una protección por desplazamiento vectorial. Casi al mismo tiempo, Hornsea uno redujo su generación y una unidad de vapor de Little Barford se desconectó. En conjunto, las pérdidas iniciales superaron los mil ciento treinta megavatios en alrededor de un segundo.

La frecuencia cayó con una rapidez superior a cero coma ciento veinticinco hercios por segundo. Ese es el umbral de RoCoF que importa para nuestra historia: una tasa, no un valor de frecuencia. Ofgem estimó que entre trescientos cincuenta y cuatrocientos treinta megavatios adicionales de generación distribuida se dispararon por protecciones antiguas sensibles a esa rapidez de cambio.

**Dirección visual**

Una línea de tiempo con tres capas separadas: vector shift ≈150 MW; Hornsea 1 −737 MW; Little Barford vapor −244 MW. Después, una banda marcada `RoCoF > 0.125 Hz/s` y una anotación «350–430 MW adicionales estimados». La voz no debe leer cada cifra de la pantalla.

**Formulación y datos en pantalla**

Vector shift ≈150 MW; Hornsea 1 −737 MW; Little Barford vapor −244 MW; pérdidas iniciales >1 130 MW (150+737+244). Banda `RoCoF > 0.125 Hz/s`; «350–430 MW adicionales estimados».

**Fidelidad**

Los 150 MW no son RoCoF; vector shift responde a desplazamiento angular/fase de tensión. Los 350–430 MW son una estimación, no una medición exacta. Las pérdidas iniciales >1,130 MW son la suma de 150+737+244, pero no sumar esa suma con el rango estimado como si fuera una única medición simultánea. El umbral se expresa en Hz/s.

## Escena 5 — La caída se frena… y después vuelve a caer

**Narración**

La frecuencia no siguió cayendo sin interrupción. La respuesta automática frenó la primera caída cerca de cuarenta y nueve coma uno hercios, alrededor de veinticinco segundos después de la falla. Luego se recuperó parcialmente y alcanzó una meseta cercana a cuarenta y nueve coma dos hercios.

Pero aproximadamente un minuto después de la perturbación, una turbina de gas de Little Barford perdió otros doscientos diez megavatios. La frecuencia volvió a descender. Cerca de cuarenta y nueve hercios se registró además una reducción neta de generación de unos doscientos megavatios, cuya causa exacta no pudo identificarse con certeza.

Cuando la frecuencia cayó por debajo de cuarenta y ocho coma ocho hercios, se activó el esquema automático de desconexión de demanda, LFDD.

**Dirección visual**

La curva cronológica debe tener cuatro fases explícitas: caída inicial; frenado alrededor de 49.1 Hz; recuperación/meseta alrededor de 49.2 Hz; segundo descenso después de la pérdida de GT1A de 210 MW y la reducción adicional alrededor de 49 Hz. Solo entonces aparece la línea umbral de 48.8 Hz y se ilumina LFDD.

**Formulación y datos en pantalla**

Frenado ≈49.1 Hz (≈25 s); meseta ≈49.2 Hz; pérdida de GT1A −210 MW; reducción adicional ≈200 MW cerca de 49 Hz (causa no identificada); umbral LFDD 48.8 Hz.

**Fidelidad**

Los tiempos y valores son los reportados por Ofgem. La reducción cercana a 200 MW alrededor de 49 Hz tiene causa no identificada con precisión; no atribuirla categóricamente a una unidad específica.

## Escena 6 — LFDD mira el valor, no la pendiente

**Narración**

Aquí aparecen dos mecanismos que no debemos confundir. RoCoF responde a la rapidez con que cambia la frecuencia. LFDD se activa cuando la frecuencia cruza un umbral de valor: cuarenta y ocho coma ocho hercios.

El informe final de Ofgem registra ochocientos noventa y dos megavatios de demanda neta desconectada en las redes locales. El informe técnico contemporáneo de ESO recoge novecientos treinta y un megavatios reportados por los operadores de distribución. Son cifras con bases de registro distintas; no se suman ni se sustituyen una por otra.

Y hay otra diferencia: el sistema de transmisión observó una reducción neta mucho menor, porque también se perdió generación distribuida. Demanda desconectada y generación que deja de producir no son la misma magnitud.

**Dirección visual**

Separar en tres paneles no aditivos: (1) RoCoF `Hz/s`; (2) LFDD `48.8 Hz`; (3) dos registros publicados: `892 MW netos, Ofgem final` y `931 MW reportados por DNO, ESO técnico`. Añadir una nota secundaria sobre ≈350 MW observados desde transmisión y la interpretación de generación distribuida adicional. Nunca utilizar una barra apilada que sugiera sumas.

**Formulación y datos en pantalla**

Tres paneles no aditivos: RoCoF en Hz/s; LFDD en 48.8 Hz; registros publicados «892 MW netos, Ofgem final» y «931 MW reportados por DNO, ESO técnico». Nota secundaria: ≈350 MW vistos desde transmisión.

**Fidelidad**

892 MW corresponde a demanda neta desconectada en redes locales en el informe final de Ofgem; 931 MW corresponde al valor de demanda reportado por DNO en el informe técnico ESO. El ≈350 MW visto desde transmisión es otra base de observación. No confundir estos valores ni presentarlos como mediciones equivalentes.

## Escena 7 — Leer la curva también exige mirar el ruido

**Narración**

La curva de frecuencia cuenta una historia, pero las mediciones reales no son una línea perfecta. Cada lectura puede contener ruido. Si usamos una ventana demasiado corta, la estimación de la pendiente puede reaccionar a fluctuaciones pequeñas. Si usamos una ventana demasiado amplia, la respuesta puede llegar tarde y ocultar un cambio rápido.

Por eso estimar una tasa de cambio exige equilibrar resolución temporal y sensibilidad al ruido. No existe una ventana universal que sea óptima para todos los sensores, señales y sistemas de protección.

**Dirección visual**

Usar la misma señal de frecuencia, ahora con puntos de muestreo y ruido sintético añadido. Comparar una ventana corta y una larga: la primera produce una pendiente más nerviosa; la segunda suaviza, pero retrasa la respuesta. Rotular «señal sintética para explicar el muestreo»; no insertar datos COVID ni fechas ajenas al evento.

**Formulación y datos en pantalla**

Señal sintética con ruido; ventana corta (pendiente nerviosa) frente a ventana larga (suavizada y retrasada). Rótulo «señal sintética para explicar el muestreo».

**Fidelidad**

Los datos de ruido son sintéticos. No mostrar un intervalo óptimo numérico ni un mínimo de 0.02 s sin un modelo reproducible con parámetros y fuente. El promedio móvil es un suavizado de ventana, no la derivada instantánea.

## Escena 8 — La pendiente también permite leer un costo

**Narración**

La misma idea sirve para estudiar una decisión. Un modelo sencillo del costo de bombear un volumen fijo de agua es jota de q igual a cero coma cuatro q al cuadrado más cincuenta sobre q. Su derivada, jota prima de q, es cero coma ocho q menos cincuenta sobre q al cuadrado: indica cómo cambia el costo cuando modificamos el caudal.

En q igual a dos, la pendiente vale menos diez coma nueve; cerca de ese punto, aumentar el caudal reduce el costo. En q igual a cinco, vale dos; allí, aumentarlo eleva el costo. Esa lectura del signo es una parte de la decisión, no la solución completa.

Encontrar dónde se detiene ese cambio de signo es la pregunta de la optimización, y la responderemos en el video de optimización.

**Dirección visual**

Transformar la señal de frecuencia en la curva `J(q)`. Mostrar dos tangentes: una descendente en q=2 con J′(2)=−10.9 y otra ascendente en q=5 con J′(5)=2. No revelar aún el punto mínimo. El cursor recorre la curva y deja la pregunta de optimización.

**Formulación y datos en pantalla**

`J(q)=0.4q²+50/q`; `J'(q)=0.8q−50/q²`; `J'(2)=−10.9` (tangente descendente); `J'(5)=2` (tangente ascendente). Sin marcar el mínimo.

**Fidelidad**

El modelo de bombeo es el mismo de V005 y no pertenece a ningún laboratorio. No asignar unidades físicas que el modelo no especifica. No anticipar el valor óptimo de V005.

## Escena 9 — La pregunta correcta depende de lo que cambia

**Narración**

Una frecuencia puede estar baja y recuperándose; otra puede estar cerca de su valor habitual y cayendo con rapidez. Una pendiente no es el valor de una señal: describe cómo cambia.

En el Laboratorio dos usarás esa lectura para decidir cuándo cortar un bosque. Esperar da más madera, pero el dinero futuro vale menos. Conviene esperar mientras la madera crezca, en proporción, más rápido que la tasa de descuento, y cortar cuando las dos tasas se igualen. Esa tasa de crecimiento nadie la mide directamente: la estimarás a partir de inventarios con diferencias finitas y con un modelo ajustado, y verás cuánto cambia la recomendación cuando cambian los datos y la tasa de descuento. La derivada convierte la pendiente en información para decidir; los datos determinan si esa decisión es confiable.

**Dirección visual**

Volver a la curva de frecuencia y superponer una tangente en dos momentos: caída pronunciada y meseta. Transición a una tarjeta del Laboratorio 2: una curva creciente de volumen de madera $V(t)$, la tasa relativa $\frac{V'}{V}$ que decrece con la edad y una recta horizontal en la tasa de descuento $r$; el corte se marca donde se cruzan, sin valores numéricos. Puntos de inventario cada cinco años sobre la curva de volumen.

**Formulación y datos en pantalla**

Curva de frecuencia con dos tangentes: pendiente pronunciada en la caída y casi nula en la meseta. Laboratorio 2: $W(t)=p\,V(t)\,e^{-rt}$; $W'(t)=p\,e^{-rt}\big(V'(t)-r\,V(t)\big)$; se corta cuando $\frac{V'(t)}{V(t)}=r$.

**Fidelidad**

La regla $\frac{V'}{V}=r$ se deduce de $W'(t)=0$ y es la que el Laboratorio 2 pide demostrar en su punto 1.1; el video la enuncia sin deducirla. No mostrar edades de corte, parámetros del modelo de crecimiento ni datos del inventario, porque son parte del trabajo del laboratorio.

## Notas de fidelidad y límites

### Cierre editorial

- El ID y la unidad operativa se conservan como aparecen en el catálogo; el rótulo de unidad no necesita pronunciarse en la voz.
- La biblia de voz identifica a Andrés como voz aprobada; la ficha histórica que menciona Kokoro `em_alex` se conserva como antecedente no vigente. No se graba ni sintetiza voz en esta etapa.
- La escena 5 y la 6 separan cronología y mecanismos para evitar una pared de cifras.
- No se modifica el máster piloto ni se producen escenas nuevas, animatics o renders.

### Narración conservada

La narración de las escenas 1 a 7 se conserva palabra por palabra; en la escena 2 solo se retiraron las comillas angulares para la lectura en voz. Las escenas 8 y 9 forman el cierre actualizado al Laboratorio 2: sus fórmulas se escriben como se pronuncian y requieren nueva voz y sincronía.

### Guía de pronunciación

RoCoF: «rócof» (tasa de cambio de la frecuencia). LFDD: «ele efe de de». ESO: «e ese o» (operador del sistema eléctrico británico, National Grid ESO). Ofgem: «ófyem». Hornsea: «jórnsi». Little Barford: «lítel bárford». Jota prima de q: lectura de J′(q).

### Tiempos provisionales

La columna `provisional_start_145ppm` de `storyboard.csv` acumula las palabras de narración a 145 palabras/min. Es provisional hasta disponer de marcas de tiempo por palabra de la locución real; las retenciones de `hold_or_read_time` se suman en el montaje.
