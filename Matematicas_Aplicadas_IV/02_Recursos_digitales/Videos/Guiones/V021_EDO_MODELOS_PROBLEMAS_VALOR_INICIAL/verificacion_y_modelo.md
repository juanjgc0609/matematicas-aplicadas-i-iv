# Verificación de modelo — V021

Cálculos reproducibles en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (SymPy 1.14.0, NumPy 2.5.3, SciPy 1.18.1).

## Enfriamiento de Newton (Escenas 1 a 4)

- Modelo: `T′=−k(T−Ta)`, `k>0`, `T(0)=T0`. Solución `T(t)=Ta+(T0−Ta)e^(−kt)`; residuo simbólico `T′+k(T−Ta)=0` y `T(0)=T0`. Origen: Cuaderno 02, celda `-004`.
- Equilibrio `T=Ta`; la pendiente es negativa si `T>Ta` y positiva si `T<Ta`. Si `k` se mide en min⁻¹, la constante de tiempo es `1/k` minutos.
- Datos de la Entrega 1 (`04_Evaluacion_de_resultados/Evaluaciones/Entrega_01_modelacion_EDO_lineales.ipynb`): `T0=85 °C`, `Ta=22 °C`, `k=0.08 min⁻¹`. Entonces `T(t)=22+63e^(−0.08t)`, constante de tiempo `12.5 min`, `T(30)≈27.72 °C`, y el tiempo para llegar a 35 °C es `ln(63/13)/0.08≈19.73 min`.
- Curvas de la Escena 1: `T(t)=22+63e^(−kt)` con `k=0.08` y `k=0.15 min⁻¹`. Parten del mismo dato inicial y se separan para `t>0` porque las leyes son distintas; con la misma ley y el mismo dato la solución es única (Escena 6).
- Campo de la Escena 4: segmentos con pendiente `−0.08(T−22)`; las curvas mostradas parten de 10, 40 y 85 °C.

## Explosión en tiempo finito (Escenas 5 y 6)

- `y′=y²`, `y(0)=1`: `y(t)=1/(1−t)`; residuo simbólico nulo e `y(0)=1`. Origen: Cuaderno 01, celda `-019`.
- `f(y)=y²` es localmente Lipschitz, de modo que hay unicidad local, pero la solución no se prolonga a `t≥1` (explosión en tiempo finito); el intervalo maximal es `(−∞,1)`.

## Enunciado usado en la Escena 6

Si `f` es continua en un entorno de `(t0,y0)` y localmente Lipschitz en `y`, uniformemente en `t`, el problema `y′=f(t,y)`, `y(t0)=y0` tiene una única solución en algún intervalo `[t0−δ,t0+δ]` (Picard–Lindelöf). Solo con continuidad se garantiza existencia local, sin unicidad (Peano). Las hipótesis son suficientes, no necesarias. Origen: Cuaderno 02, celda `-009`.
