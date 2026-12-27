# Verificación numérica — V022

Problema de referencia del Cuaderno 05 (`03_Experimentos_de_aprendizaje/Notebooks/Unidad_1/Cuaderno_05_aplicaciones_de_edo_y_metodos_de_orden_superior.ipynb`, celda `-011`): `y′=−10y`, `y(0)=1`, `0≤t≤0.5`; solución exacta `e^(−5)=0.006737946999`. Reproducción en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (NumPy 2.5.3, SciPy 1.18.1).

| n | Heun | Error Heun | RK4 | Error RK4 |
|---:|---:|---:|---:|---:|
| 5 | 0.031250000 | 0.024512053 | 0.007415771 | 6.77824e−4 |
| 10 | 0.009094947 | 0.002357000 | 0.006764675 | 2.67285e−5 |
| 20 | 0.007174648 | 0.000436701 | 0.006739299 | 1.35164e−6 |
| 40 | 0.006835007 | 0.000097060 | 0.006738023 | 7.60790e−8 |
| 80 | 0.006760973 | 0.000023026 | 0.006737952 | 4.51308e−9 |

## Factores de amplificación (Escena 4)

Con `h=0.1` y `λ=−10`, `z=hλ=−1`. Heun: `R(z)=1+z+z²/2=0.5`, de modo que `y5=0.5⁵=1/32=0.03125` (exacto). RK4: `R(z)=1+z+z²/2+z³/6+z⁴/24=0.375`, `y5=0.375⁵=0.007415771484375`. Heun/exacta `≈4.64`; error relativo de RK4 `≈10.06 %`.

## Refinamiento y orden observado (Escena 5)

- Cocientes de error al duplicar n: Heun 10.40, 5.40, 4.50, 4.22 (órdenes observados 3.38, 2.43, 2.17, 2.08); RK4 25.36, 19.77, 17.77, 16.86 (órdenes 4.66, 4.31, 4.15, 4.08).
- Los cocientes se acercan a 4 y 16 (órdenes globales 2 y 4) solo en el régimen asintótico; las primeras muestras se desvían.

## Costo (Escenas 3, 4 y 8)

Heun evalúa `f` dos veces por paso y RK4 cuatro veces: con `n=5`, 10 y 20 evaluaciones, respectivamente.

## Control adaptativo y eventos (Escena 7)

Cuaderno 05, celda `-008`: `y′=−2y+sin 3t`, `y(0)=1`, `solve_ivp` (RK45) con `rtol=1e−7`, `atol=1e−9` y evento terminal `y=0.5`; salida con SciPy 1.18.1: evento en `t≈0.85486`, 74 evaluaciones. Las tolerancias controlan el error local estimado; no certifican el error global.

## Simulador

`simulador_heun_rk4.html`: `y′=−ky`, `y(0)=1` en `[0,3]`. Con `k=2` y `n=6`, `h=0.5` y `z=hk=1`: los factores por paso son 0.5 (Heun) y 0.375 (RK4), los mismos del ejemplo del video.
