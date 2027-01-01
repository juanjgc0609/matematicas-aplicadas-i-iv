# Verificación de Lyapunov y bifurcaciones — V026

Cálculos reproducibles en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (SymPy 1.14.0, NumPy 2.5.3, SciPy 1.18.1).

## Energía y Lyapunov (Escenas 1 a 4)

- Péndulo amortiguado de la Entrega 5 (`04_Evaluacion_de_resultados/Evaluaciones/Entrega_05_sistemas_no_lineales_poblaciones.ipynb`) y del Cuaderno 9: `θ′=ω`, `ω′=−sinθ−cω`, `H=½ω²+1−cosθ`; sustituyendo, `Ḣ=−cω²≤0` (simplificación simbólica exacta).
- Oscilador amortiguado del Cuaderno 11 (`03_Experimentos_de_aprendizaje/Notebooks/Unidad_3/Cuaderno_11_sistemas_hamiltonianos_energia_y_bifurcaciones.ipynb`, sección 2, ): `x′=v`, `v′=−x−cv`, `V=½(x²+v²)`, `V̇=−c v²`.
- LaSalle: los conjuntos de nivel `{V≤ρ}` son discos cerrados, compactos y positivamente invariantes porque `V̇≤0`. El conjunto `{V̇=0}` es `v=0`; en él `v′=−x`, de modo que el mayor subconjunto invariante es el origen para `c>0`, y toda trayectoria converge a `(0,0)`.
- Definición usada en la Escena 3: `V(0)=0`, `V(X)>0` para `X≠0` en un entorno, `V` de clase C¹; `V̇≤0` da estabilidad y `V̇<0` para `X≠0` da estabilidad asintótica local (Cuaderno 11, sección 2).

## RK4 frente a Störmer–Verlet (Escena 5)

Sección 3 del Cuaderno 11, reejecutada con SciPy 1.18.1 y NumPy 2.5.3: `x′=v`, `v′=−x`, `x(0)=1`, `v(0)=0`, `E0=0.5`.

| h | T | pasos | máx. abs(E−E0) RK4 | máx. abs(E−E0) Verlet |
|---:|---:|---:|---:|---:|
| 0.5 | 1000 | 2000 | 0.1716 | 0.03125 |
| 0.1 | 200 | 2000 | 1.39e−5 | 1.25e−3 |

- Con `h=0.5`, la energía de RK4 decrece de forma monótona hasta `E(T)−E0=−0.1716`, una pérdida del 34.3 % de `E0`. La de Verlet oscila entre `−0.03125` y `0`; la amplitud coincide con `h²/8`.
- Con `h=0.1` y `T=200` el error de RK4 es unas 90 veces menor que el de Verlet: la ventaja del método simpléctico es de largo plazo y depende de h y T. Por eso el cuaderno usa ahora `h=0.5` y `T=1000`.

## Bifurcación transcrítica (Escenas 6 a 8)

- `x′=rx−x²=x(r−x)`; equilibrios `x*=0` y `x*=r`; `f′(0)=r`, `f′(r)=−r`: las ramas se cruzan en `(0,0)` e intercambian estabilidad.
- En `r=0`: `x′=−x²`, `f′(0)=0`, no hiperbólico y semiestable en la recta real (atrae desde la derecha y repele desde la izquierda).
- Para `r>0`: `V=½(x−r)²`, `V̇=−x(x−r)²` (factorización simbólica). `V̇<0` para todo `x>0`, `x≠r`; como `x>0` es invariante, toda condición inicial positiva converge a `r`.
- Fuente: versión docente de la Entrega 6 (`Paquete_Docente/Evaluaciones/Entrega_06_hamiltonianos_energia_bifurcaciones.ipynb`, celda 7). La Entrega 6 del estudiante no la incluye.

## Bifurcación de horquilla (Escena 8)

- Entrega 6 del estudiante (`04_Evaluacion_de_resultados/Evaluaciones/Entrega_06_hamiltonianos_energia_bifurcaciones.ipynb`, μ=−1, 0, 1) y `simulador_lyapunov_bifurcaciones.html`: `x′=μx−x³=−W′(x)`, `W=x⁴/4−μx²/2`; `Ẇ=−x²(x²−μ)²≤0`.
- `μ<0`: el origen es el único equilibrio y es asintóticamente estable. `μ=0`: `W=x⁴/4` definida positiva y `Ẇ=−x⁶<0` para `x≠0`: el origen es asintóticamente estable y no hiperbólico. `μ>0`: `W″(0)=−μ<0`, el origen es un máximo local de W e inestable, de modo que W no es función de Lyapunov del origen; en `±√μ`, `W″=2μ>0` y `W−W(±√μ)=W+μ²/4` es una función de Lyapunov local de cada equilibrio estable.
- El simulador llama V a este potencial; el video usa W.

## Coherencia con la Entrega 6 (versión docente)

Problema rígido `y′=−1000(y−cos t)−sin t`, `y(0)=0`, con referencia exacta `cos t−e^(−1000t)`: Radau en `[0,10]` con `rtol=1e−7`, `atol=1e−9` da error máximo `1.80e−6<3e−6`.
