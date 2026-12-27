# Verificación de modelo — V023

Cálculos reproducibles en `verificacion_numerica/verificar_guiones_IV.py` (en la carpeta de guiones del curso) (NumPy 2.5.3, SymPy 1.14.0, SciPy 1.18.1). Modelo del Cuaderno 10 (`03_Experimentos_de_aprendizaje/Notebooks/Unidad_2/Cuaderno_10_sistemas_masa_resorte.ipynb`, celda `-008`): `m=1`, `k=4`, matriz `A=[[0,1],[−4,−β]]`, traza `−β`, determinante `4`, discriminante `β²−16`.

## Clasificación por traza y determinante (Escena 4)

| β | traza | det | discriminante | autovalores | tipo |
|---:|---:|---:|---:|---|---|
| 0 | 0 | 4 | −16 | ±2i | centro (órbitas cerradas) |
| 0.5 | −0.5 | 4 | −15.75 | −0.25±1.98431i | foco estable |
| 4 | −4 | 4 | 0 | −2 doble | nodo impropio estable (crítico, defectivo) |
| 5 | −5 | 4 | 9 | −1, −4 | nodo estable |

- `β=5`: autovectores proporcionales a `(−1,1)` para `λ=−1` y a `(−1/4,1)` para `λ=−4`.
- `β=4`: `ker(A+2I)` está generado por `(−1/2,1)` (proporcional a `(−1,2)`); un vector generalizado `w` cumple `(A+2I)w=(1,−2)`, por ejemplo `w=(1/2,0)`. Forma de Jordan `[[−2,1],[0,−2]]`; la solución contiene `t e^(−2t)`.

## Silla y ejemplo del Cuaderno 07 (Escena 5)

- Silla: `diag(1,−2)`, autovalores `1` y `−2`, determinante `−2<0`. No se obtiene con el sistema masa–resorte de parámetros positivos (su determinante es `k/m>0`).
- Cuaderno 07, celda `-015`: `A=[[2,8],[−1,−2]]`, traza 0, determinante 4, polinomio `λ²+4`, autovalores `±2i` (centro).

## Respuesta forzada (Escena 7)

Para `m x″+βx′+kx=F0 cos(Ωt)`, la amplitud estacionaria es `F0/√((k−mΩ²)²+(βΩ)²)`. Con `m=1`, `k=4`, `β=0.5`, `F0=1`, `Ω=1.5` (valores por defecto de la celda interactiva del Cuaderno 10 con `F0=1`): `0.525226`; la integración numérica (`solve_ivp`, `rtol=1e−10`) da `0.525226` en `t∈[60,80]`.

## Origen de cada figura

Escenas 1, 2, 4 y 7: Cuaderno 10, celda `-008` y `simulador_masa_resorte.html`. Escena 5: Cuaderno 07, celda `-015`, Cuaderno 09, celda `-008` y `simulador_retratos_fase_lineales.html`. Escena 8: Entrega 3 (`x″+0.72x′+4x=0`).
