# Verificación de estabilidad — V024

Cálculos reproducibles en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (SciPy 1.18.1, NumPy 2.5.3, SymPy 1.14.0). Cuaderno de origen: `03_Experimentos_de_aprendizaje/Notebooks/Unidad_2/Cuaderno_11_estabilidad_rigidez_bdf_radau.ipynb`.

## Problema rígido (Escenas 1 y 2)

- `y′=−1000(y−cos t)−sin t`, `y(0)=0`; solución exacta `y(t)=cos t−e^(−1000t)` (residuo simbólico nulo).
- Escalas aproximadas: `τ_fast=1/1000=0.001`, `τ_slow≈1`.

## Factores de amplificación (Escenas 3, 4 y 6)

- Euler explícito: `R(z)=1+z`; sobre el eje real negativo, `|R|<1` exige `−2<hλ<0`. Con `λ=−1000`, `0<h<0.002`. `R(−2)=−1`, `R(−2.1)=−1.1`. Pasos de la Entrega 6: `h=0.01 ⇒ R=−9` (inestable), `h=0.001 ⇒ R=0`.
- Euler implícito: `R(z)=1/(1−z)`, `R→0` cuando `z→−∞` (A estable y L estable).
- Trapecio: `R(z)=(1+z/2)/(1−z/2)`, `R→−1` cuando `z→−∞` (A estable, no L estable).
- RK45 (Dormand–Prince, función de estabilidad de quinto orden `1+z+z²/2+z³/6+z⁴/24+z⁵/120+z⁶/600`): frontera real `z≈−3.3066`, es decir `h≲0.0033` con `λ=−1000`; al menos unos 302 pasos en `[0,1]`, coherente con los 378 pasos observados.

## Comparación de integradores (Escena 5)

Cuaderno 11, celdas `-006` y `-013`, `rtol=1e−6`, `atol=1e−8`, intervalo `[0,1]`, SciPy 1.18.1:

| Método | Pasos | Evaluaciones | Jacobianos | LU | Error máximo (600 puntos) |
|---|---:|---:|---:|---:|---:|
| RK45 | 378 | 2270 | 0 | 0 | 6.94e−7 |
| Radau | 54 | 398 | 3 | 46 | 1.53e−5 |
| BDF | 113 | 240 | 4 | 28 | 1.05e−6 |

La celda `-006` imprime `len(sol.t)` (nodos), que es el número de pasos más uno (379, 55 y 114). Los conteos cambian con la versión y las tolerancias.

## Método de líneas (Escena 7)

`u_t=u_xx` en `[0,1]` con Dirichlet y `N` nodos interiores, `Δx=1/(N+1)`: `λ_j=−(4/Δx²)sin²(jπΔx/2)`.

| N | Δx | λ_min | λ_min·Δx² | λ de menor magnitud | h máx. Euler (Δx²/2) |
|---:|---:|---:|---:|---:|---:|
| 10 | 0.09091 | −474.2 | −3.919 | −9.803 | 4.13e−3 |
| 20 | 0.04762 | −1754.2 | −3.978 | −9.851 | 1.13e−3 |
| 30 | 0.03226 | −3834.1 | −3.990 | −9.861 | 5.20e−4 |
| 40 | 0.02439 | −6714.1 | −3.994 | −9.865 | 2.97e−4 |
| 80 | 0.01235 | −26234.1 | −3.999 | −9.868 | 7.62e−5 |

`max|λ_j|·Δx²→4`, mientras el autovalor de menor magnitud tiende a `−π²≈−9.87`. Celda `-010` (N=30): RK45 con 302 evaluaciones y Radau con 50; máximo autovalor real de la matriz `−9.861`.
