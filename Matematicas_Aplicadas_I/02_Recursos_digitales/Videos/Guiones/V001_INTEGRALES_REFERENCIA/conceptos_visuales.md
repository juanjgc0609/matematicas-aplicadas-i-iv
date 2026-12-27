# Conceptos visuales — V001 — La integral: sumar lo que cambia

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se mantienen consistentes entre escenas.

## S01 — Un viaje sencillo… hasta que la velocidad cambia
- **Ancla de voz:** Un auto mantiene cuarenta kilómetros por hora durante dos horas.
- **Entrada de la acción visual:** «El área debajo forma un rectángulo»
- **Idea visual:** El reloj avanza dos horas; se dibuja v=40 y un límite móvil llena el rectángulo mientras avanza el odómetro; el rectángulo se curva al cambiar la velocidad.
- **Cámara y composición:** Plano general del auto que pasa a la gráfica; cámara fija sobre los ejes mientras se llena el área.
- **Inferencia matemática:** Con tasa constante, el total es tasa por tiempo y coincide con el área del rectángulo.
- **Datos/fórmulas:** 40\,\frac{\mathrm{km}}{\mathrm h}\times2\,\mathrm h=80\,\mathrm{km}

## S02 — Una tasa y lo que se acumula
- **Ancla de voz:** Esa pregunta abre la Unidad tres de Matemáticas Aplicadas.
- **Entrada de la acción visual:** «Volvamos al auto»
- **Idea visual:** Montaje de instrumentos de tasa con su totalizador desconocido; vuelve el auto con v(t)=20+5t² y dos franjas de estimación constante.
- **Cámara y composición:** Mosaico de instrumentos que se transforman entre sí; regreso a plano fijo de la gráfica del auto.
- **Inferencia matemática:** Una tasa variable no se convierte en total multiplicando por un solo valor; las estimaciones constantes solo acotan.
- **Datos/fórmulas:** v(t)=20+5t² km/h, 0≤t≤2 h; estimaciones constantes 20×2=40 km y 40×2=80 km.

## S03 — Partir el tiempo para estimar
- **Ancla de voz:** Dividamos las dos horas en cuatro tramos iguales: media hora cada uno.
- **Entrada de la acción visual:** «Así aproximamos la curva con rectángulos»
- **Idea visual:** La regla se divide en cuatro mitades de hora; se construyen uno por uno los rectángulos izquierdos y derechos; se resaltan faltantes y sobrantes.
- **Cámara y composición:** Cámara fija sobre la gráfica; acercamiento breve al primer rectángulo de 10 km.
- **Inferencia matemática:** Las sumas izquierda y derecha son dos estimaciones del mismo total; con una curva creciente, una queda por debajo y la otra por encima.
- **Datos/fórmulas:** \Delta t=0.5\,\mathrm h;\quad20\,\frac{\mathrm{km}}{\mathrm h}\times0.5\,\mathrm h=10\,\mathrm{km} Suma izquierda L₄=48.75 km; suma derecha R₄=58.75 km; punto medio M₄=53.125 km (solo en pantalla).

## S04 — Hacer más pequeños los tramos
- **Ancla de voz:** Con cuatro tramos, la brecha es diez kilómetros.
- **Entrada de la acción visual:** «Los excesos de la derecha se apilan en una columna»
- **Idea visual:** Las franjas de exceso se apilan en una columna de 10 km; la columna adelgaza a 5, 2.5 y 1.25 km al duplicar n; una recta numérica estrecha el rango del total.
- **Cámara y composición:** Gráfica reducida a la izquierda; columna y recta numérica ganan protagonismo a la derecha.
- **Inferencia matemática:** Para una tasa monótona, la brecha entre sumas es proporcional al ancho del tramo y tiende a cero.
- **Datos/fórmulas:** R_n-L_n=\Delta t\,[v(2)-v(0)] Brechas: 10 km (n=4), 5 km (n=8), 2.5 km (n=16), 1.25 km (n=32).

## S05 — Ahora sí: la integral definida
- **Ancla de voz:** En cada tramo multiplicamos una velocidad representativa por su ancho y sumamos.
- **Entrada de la acción visual:** «Ese límite se llama integral definida.»
- **Idea visual:** La sigma se transforma en integral; el límite móvil b recorre de 0 a 2 y el área crece junto con D(b); aparece el valor exacto.
- **Cámara y composición:** Plano frontal de la gráfica; acercamiento al símbolo durante la transformación y regreso al plano general.
- **Inferencia matemática:** La integral definida es el límite común de las sumas y acumula la tasa con sus unidades.
- **Datos/fórmulas:** \int_0^2v(t)\,dt=\lim_{n\to\infty}\sum_{i=1}^{n}v(\xi_i)\,\Delta t Valor exacto 160/3≈53.333 km; unidades: km/h por h da km.

## S06 — Potencia y energía
- **Ancla de voz:** En la red, la potencia indica qué tan rápido se consume energía; el medidor acumula el total.
- **Entrada de la acción visual:** «Con seis intervalos de una hora»
- **Idea visual:** Cada intervalo aporta energía al totalizador; n aumenta hasta error menor al 1 %; trapecio, Simpson simple y Simpson compuesto; señal con pico estrecho con 6 y 12 intervalos.
- **Cámara y composición:** Edificio y medidor a la izquierda; gráfica de potencia a la derecha; acercamiento a las tres lecturas de Simpson.
- **Inferencia matemática:** Más lecturas reducen el error con mayor costo; Simpson es exacto para cuadráticas, pero ninguna regla ve lo que ocurre entre lecturas.
- **Datos/fórmulas:** P(s)=40+5s+(41/60)s(6−s) kW, 0≤s≤6 (s=t−6, horas desde las 6:00). n=6: izquierda 338.9 kWh y derecha 368.9 kWh; exacto 354.6 kWh; con n=26, error menor al 1 %. Simpson simple: (6/6)[P(0)+4P(3)+P(6)]=354.6 kWh, con P(0)=40, P(3)=61.15 y P(6)=70 kW. \Delta E=\int_a^bP(t)\,dt;\quad\mathrm{kW}\cdot\mathrm h=\mathrm{kWh}

## S07 — Caudal y volumen inicial
- **Ancla de voz:** Mira el tanque.
- **Entrada de la acción visual:** «Este modelo añade unos sesenta y cuatro metros cúbicos.»
- **Idea visual:** Tres tanques con niveles 20, 50 y 80 m³ reciben el mismo incremento; la curva de caudal acumula un área verde de 63.6 m³.
- **Cámara y composición:** Tanques a la izquierda y curva a la derecha; seguimiento del nivel que sube.
- **Inferencia matemática:** La cantidad final es la inicial más lo acumulado; el incremento no depende del punto de partida.
- **Datos/fórmulas:** q(t)=14−(6583/3885)t+(554/3885)t²−t⁴/7770 m³/h, 0≤t≤6; q(0)=14, q(6)=8.8; ΔV≈63.6 m³; niveles finales 83.6, 113.6 y 143.6 m³ para V₀=20, 50, 80. V(6)=V_0+\int_0^6q(t)\,dt

## S08 — Una tasa que primero sube y luego baja
- **Ancla de voz:** Pensemos en una población cuya tasa de crecimiento primero sube y luego baja.
- **Entrada de la acción visual:** «las sumas izquierda y derecha dan cerca de ciento dos»
- **Idea visual:** Se construyen seis rectángulos por cada lado; huecos y excesos se rayan; la recta numérica muestra 101.5, 107.4 y 109; N(8)≈359.
- **Cámara y composición:** Gráfica a pantalla completa; recta numérica amplia en la franja inferior.
- **Inferencia matemática:** Con una tasa no monótona, ambas sumas pueden quedar del mismo lado del valor exacto.
- **Datos/fórmulas:** r(t)=30t e^(−t/2) individuos/año, 0≤t≤8; seis intervalos de 4/3 de año: L₆≈101.5, R₆≈107.4; exacto ≈109.0; N(8)=250+109≈359.

## S09 — Del modelo al Laboratorio 3
- **Ancla de voz:** Electricidad, agua, movimiento y población: tasas distintas, una estructura común.
- **Entrada de la acción visual:** «La cantidad final es la inicial más lo acumulado.»
- **Idea visual:** Las aplicaciones convergen en Q(b)=Q(a)+∫r; curva de potencia con trapecio, Simpson y referencia adaptativa; enfriamiento con solución exacta y pasos de Euler; lema final.
- **Cámara y composición:** Tres columnas que convergen al centro; dos paneles del laboratorio; plano limpio con el lema.
- **Inferencia matemática:** La cantidad final es la inicial más lo acumulado; elegir método es una decisión justificada por la pregunta.
- **Datos/fórmulas:** Q(b)=Q(a)+\int_a^br(t)\,dt;\quad Q_0=Q(a) Laboratorio 3: energía a partir de potencia variable (trapecio, Simpson y referencia adaptativa); enfriamiento de Newton con Euler, solución exacta, error y estabilidad.
