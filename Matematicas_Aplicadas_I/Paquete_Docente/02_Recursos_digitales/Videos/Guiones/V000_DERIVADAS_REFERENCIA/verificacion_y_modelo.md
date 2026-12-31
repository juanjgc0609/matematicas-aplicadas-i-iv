# Verificación y modelo — V000

Reproducción en `verificacion_numerica/verificar_V000_V001.py` (NumPy 2.5.3, SciPy 1.18.1).

## Cifras narradas

- Modelo de bombeo de V005 (escena 8): `J(q)=0.4q²+50/q`, `J′(q)=0.8q−50/q²`; `J′(2)=−10.9` y `J′(5)=2`: el signo cambia entre `q=2` y `q=5`, de modo que el mínimo del intervalo está entre ambos.
- Pérdidas iniciales del evento de Gran Bretaña: `150+737+244=1131 MW`, por encima de los 1130 MW que cita Ofgem como pérdida inicial acumulada.

## Fuentes externas

Las magnitudes del apagón del 9 de agosto de 2019 (Ofgem y National Grid ESO) se documentan en `fuentes_y_alcance.md`; no se recalculan aquí y se narran como cifras reportadas por esas fuentes.

## Estado

- Laboratorio 2 (escena 9): `W(t)=pV(t)e^(−rt)`, `W'(t)=pe^(−rt)(V'(t)−rV(t))`; como `pe^(−rt)>0`, el signo de `W'` es el de `V'−rV`, y en un máximo interior `V'/V=r`.

Corte final aprobado. Las escenas 8 y 9 se actualizaron: la 8 atribuye el modelo de bombeo a V005 y la 9 transfiere al Laboratorio 2 vigente. Ambas requieren nueva voz y sincronía, y la escena 9 una nueva animación de la tarjeta del laboratorio.
