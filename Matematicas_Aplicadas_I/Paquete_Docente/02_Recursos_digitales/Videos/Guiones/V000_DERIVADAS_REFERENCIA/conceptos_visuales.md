# Conceptos visuales — V000 — Cuando la frecuencia cambia demasiado rápido

La visualización debe construir la idea, no decorar la narración. Los siguientes estados se mantienen consistentes entre escenas.

## S01 — La red no espera a que el valor llegue al límite
- **Ancla de voz:** A las cuatro y cincuenta y dos de la tarde del nueve de agosto de dos mil diecinueve, un rayo provocó una falla breve en una línea de transmisión de Gran Bretaña.
- **Entrada de la acción visual:** «la frecuencia comenzó a caer»
- **Idea visual:** Relámpago, despeje de línea, pérdida de aportes y caída del medidor; la pregunta aparece antes del término derivada.
- **Cámara y composición:** Macro de la línea y del medidor; corte breve a negro al formular la pregunta.
- **Inferencia matemática:** La rapidez del cambio puede importar antes de que la frecuencia cruce un valor extremo.
- **Datos/fórmulas:** 16:52:33 BST; despeje de falla ≈80 ms.

## S02 — Un valor y una rapidez cuentan historias distintas
- **Ancla de voz:** Una frecuencia puede estar por debajo de su valor habitual y, aun así, estar recuperándose.
- **Entrada de la acción visual:** «La frecuencia se mide en hercios.»
- **Idea visual:** Mantener igual altura en dos curvas y cambiar la pendiente.
- **Cámara y composición:** Cámara frontal fija; cambio de inclinación resaltado con tangentes; unidades junto a cada eje.
- **Inferencia matemática:** El valor y la tasa de cambio no son la misma magnitud.
- **Datos/fórmulas:** Hz frente a Hz/s.

## S03 — De una secante a la derivada
- **Ancla de voz:** Un instrumento no observa una señal en todos los instantes posibles.
- **Entrada de la acción visual:** «Esa razón es la pendiente de una secante.»
- **Idea visual:** Reducir h, mover secante hacia tangente y volver a muestras discretas para relé.
- **Cámara y composición:** Dolly-in al intervalo, luego macro a la tangente; cerrar en la forma discreta.
- **Inferencia matemática:** La derivada es el límite de razones de cambio promedio; los instrumentos trabajan con señal procesada.
- **Datos/fórmulas:** Cociente discreto Δf/Δt entre dos muestras y su límite: f'(t)=\lim_{h\to0}\frac{f(t+h)-f(t)}{h}

## S04 — La primera perturbación y el umbral de RoCoF
- **Ancla de voz:** En el evento británico, la primera pérdida no tuvo una sola causa.
- **Entrada de la acción visual:** «Unos ciento cincuenta megavatios de generación distribuida»
- **Idea visual:** Anotar 150 MW vector shift, −737 MW Hornsea, −244 MW vapor; después banda RoCoF >0.125 Hz/s y estimación 350–430 MW.
- **Cámara y composición:** Plano de timeline horizontal; cada mecanismo ocupa una banda etiquetada y no aditiva.
- **Inferencia matemática:** El cambio de fase, pérdida de generación y RoCoF son mecanismos distintos.
- **Datos/fórmulas:** Vector shift ≈150 MW; Hornsea 1 −737 MW; Little Barford vapor −244 MW; pérdidas iniciales >1 130 MW (150+737+244). Banda RoCoF > 0.125 Hz/s; «350–430 MW adicionales estimados».

## S05 — La caída se frena… y después vuelve a caer
- **Ancla de voz:** La frecuencia no siguió cayendo sin interrupción.
- **Entrada de la acción visual:** «La respuesta automática frenó la primera caída»
- **Idea visual:** Marcar 49.1 Hz a 25s, recuperación/meseta 49.2 Hz a 45s, luego −210 MW de GT1A y reducción adicional ~200 MW alrededor de 49 Hz.
- **Cámara y composición:** Seguimiento de la curva; pausas en cada fase; no interpolar como dato medido si no hay puntos completos.
- **Inferencia matemática:** La frecuencia no cayó monotónicamente; la cronología tiene fases diferenciadas.
- **Datos/fórmulas:** Frenado ≈49.1 Hz (≈25 s); meseta ≈49.2 Hz; pérdida de GT1A −210 MW; reducción adicional ≈200 MW cerca de 49 Hz (causa no identificada); umbral LFDD 48.8 Hz.

## S06 — LFDD mira el valor, no la pendiente
- **Ancla de voz:** Aquí aparecen dos mecanismos que no debemos confundir.
- **Entrada de la acción visual:** «RoCoF responde a la rapidez»
- **Idea visual:** Mostrar RoCoF Hz/s, LFDD 48.8 Hz; cuadro separado de 892 Ofgem neto y 931 ESO reportado por DNO.
- **Cámara y composición:** Panel tripartito no aditivo; zoom al cruce; evitar barras apiladas.
- **Inferencia matemática:** LFDD responde al valor; los reportes tienen bases distintas; demanda y generación no son equivalentes.
- **Datos/fórmulas:** Tres paneles no aditivos: RoCoF en Hz/s; LFDD en 48.8 Hz; registros publicados «892 MW netos, Ofgem final» y «931 MW reportados por DNO, ESO técnico». Nota secundaria: ≈350 MW vistos desde transmisión.

## S07 — Leer la curva también exige mirar el ruido
- **Ancla de voz:** La curva de frecuencia cuenta una historia, pero las mediciones reales no son una línea perfecta.
- **Entrada de la acción visual:** «Si usamos una ventana demasiado corta»
- **Idea visual:** Comparar ventana corta nerviosa y ventana larga suavizada pero retardada.
- **Cámara y composición:** Dos paneles sincronizados y un control de ventana; cámara fija para comparar.
- **Inferencia matemática:** La derivada estimada depende de resolución y ruido; no existe ventana universal óptima.
- **Datos/fórmulas:** Señal sintética con ruido; ventana corta (pendiente nerviosa) frente a ventana larga (suavizada y retrasada). Rótulo «señal sintética para explicar el muestreo».

## S08 — La pendiente también permite leer un costo
- **Ancla de voz:** La misma idea sirve para estudiar una decisión.
- **Entrada de la acción visual:** «Su derivada, jota prima de q»
- **Idea visual:** Mostrar tangentes en q=2 y q=5 con derivadas de signos opuestos.
- **Cámara y composición:** Plano cartesiano estable; tangente y cursor sobre q.
- **Inferencia matemática:** El signo de la derivada indica si un pequeño aumento de q reduce o eleva el costo.
- **Datos/fórmulas:** J(q)=0.4q²+50/q; J'(q)=0.8q−50/q²; J'(2)=−10.9 (tangente descendente); J'(5)=2 (tangente ascendente). Sin marcar el mínimo.

## S09 — La pregunta correcta depende de lo que cambia
- **Ancla de voz:** Una frecuencia puede estar baja y recuperándose; otra puede estar cerca de su valor habitual y cayendo con rapidez.
- **Entrada de la acción visual:** «Una pendiente no es el valor de una señal»
- **Idea visual:** Alternar pendiente pronunciada y casi nula; transicionar a la tarjeta del Laboratorio 2: volumen de madera, tasa relativa decreciente y recta en r.
- **Cámara y composición:** Reutilizar motivo de la secante; terminar en plano limpio, sin lista de fórmulas.
- **Inferencia matemática:** La derivada describe cómo cambia una cantidad.
- **Datos/fórmulas:** Curva de frecuencia con dos tangentes. Laboratorio 2: W(t)=pV(t)e^(−rt); se corta cuando V'(t)/V(t)=r.
