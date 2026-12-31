# Verificación y modelo — V001

Reproducción en `verificacion_numerica/verificar_V000_V001.py` (NumPy 2.5.3, SciPy 1.18.1).

## Cifras narradas

- Viaje: `v(t)=20+5t²` km/h en `[0,2]` h; con 4 tramos, suma izquierda `48.75 km` y derecha `58.75 km`; valor exacto `160/3≈53.33 km`; brechas `10`, `5` y `2.5` al duplicar los tramos.
- Potencia y energía: `P(t)=40+5t+(41/60)t(6−t)` en `[0,6]`; energía exacta `354.6`; con 6 tramos, `338.9` y `368.9`; con 26 tramos, errores relativos de `0.986 %` y `0.966 %` (ambos menores que 1 %, por poco).
- Caudal y volumen: `q(6)=8.8` y volumen acumulado en `[0,6]` de `63.57`.
- Población con tasa `30te^(−t/2)` en `[0,8]` y 6 tramos: izquierda `101.5`, derecha `107.4`, exacto `109.0`.

## Estado

Corte final aprobado. La escena 9 se actualizó al Laboratorio 3 vigente, el tanque de agua lluvia, y requiere nueva voz, sincronía y animación de la tarjeta del laboratorio; las marcas de pausa del corte original se conservan como indicaciones en Dirección visual.
