# Verificación del sistema — V025

Cálculos reproducibles en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (SymPy 1.14.0, SciPy 1.18.1). Modelo del Cuaderno 14 (`03_Experimentos_de_aprendizaje/Notebooks/Unidad_3/Cuaderno_14_modelos_poblacionales_no_lineales.ipynb`, celda `-004`): `R′=0.1R−0.00002RF`, `F′=0.0001RF−0.04F`, campo `G(R,F)`.

## Nulclinas, signos y equilibrios (Escenas 3 y 4)

- Nulclinas: `R′=0` si `R=0` o `F=5000`; `F′=0` si `F=0` o `R=400`.
- Signos por región (evaluados en puntos interiores): `R<400, F<5000`: `R′>0`, `F′<0`; `R>400, F<5000`: `R′>0`, `F′>0`; `R>400, F>5000`: `R′<0`, `F′>0`; `R<400, F>5000`: `R′<0`, `F′<0`. El giro alrededor de la coexistencia es antihorario en el plano (R,F).
- Equilibrios: `(0,0)` y `(400,5000)`. `J(0,0)=[[0.1,0],[0,−0.04]]`: silla.

## Linealización (Escena 5)

`J(400,5000)=[[0,−0.008],[0.5,0]]`; polinomio `λ²+0.004`; autovalores `±i√0.004≈±0.0632456i`. Período de la linealización `2π/√0.004≈99.35`; período numérico de la órbita que pasa por `(420,5000)`: `≈99.36` (`solve_ivp`, `rtol=1e−11`). El equilibrio no es hiperbólico.

## Cantidad conservada (Escena 6)

`H=δR−γ ln R+βF−α ln F`, con `α=0.1`, `β=0.00002`, `δ=0.0001`, `γ=0.04`, para `R,F>0`.
- `dH/dt=H_R R′+H_F F′=0` (simplificación simbólica exacta).
- Hessiano `diag(γ/R², α/F²)` definido positivo: `H` es estrictamente convexa en el primer cuadrante, con gradiente nulo solo en `(400,5000)`. Por tanto, toda curva de nivel con `R,F>0` es una curva cerrada alrededor del equilibrio, no solo las cercanas.

## Correspondencia con los simuladores

`simulador_no_lineal.html`: `x′=αx−βxy`, `y′=δxy−γy` con valores por defecto `α=1`, `β=0.1`, `δ=0.075`, `γ=1.5`; equilibrio `(γ/δ, α/β)=(20,10)`; `β` mínimo `0.02`. Es la misma estructura en otra escala; no reproduce los valores del Cuaderno 14.
