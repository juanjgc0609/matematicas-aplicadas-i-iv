# Verificación del modelo — V027

Reproducción en `verificacion_numerica/verificar_guiones_IV.py` (sección V027). Cifras de las secciones 2 y 3 de `03_Experimentos_de_aprendizaje/Notebooks/Unidad_3/Cuaderno_12_calibracion_y_validacion_de_modelos_dinamicos.ipynb`, re-ejecutada completa con SciPy 1.18.1 y NumPy 2.5.3.

## Modelo y datos

`x1′=−k12 x1`, `x2′=k12 x1−k2 x2`, `X(0)=(1,0)`; `θ_true=(0.45, 0.18)`; 51 tiempos en `[0,10]`; error de medición reproducible de amplitud 0,008 en ambos estados; validación: índices con `i mod 5 = 0` (11 tiempos, incluido `t=0`); entrenamiento: 40 tiempos, el primero en `t=0.2`. `simulate_two_comp` integra siempre desde `t=0` con `t_eval` en los tiempos pedidos, de modo que la condición inicial se impone en `t=0`.

## Resultados

- `θ̂=(0.45164904, 0.17906724)`.
- RMSE de entrenamiento `0.0080249`; RMSE de validación `0.0087427`. Ambos son del orden de `σ=0.008` (con el ruido puro, sin error de modelo: `0.0081166` y `0.0085987`).
- Valores singulares del Jacobiano de residuos `(8.97921, 3.93390)`; condición local `2.2825`.
- Error estándar lineal `σ̂·sqrt(diag((JᵀJ)⁻¹))≈(0.00207, 0.00091)`, con `σ̂²=‖r‖²/(80−2)` y `σ̂≈0.00813`; `|θ̂−θ_true|=(0.00165, 0.00093)`, es decir, 0.80 y 1.03 errores estándar.

## Identificabilidad estructural (Escena 5)

`x1(t)=e^(−k12 t)` no depende de `k2`: `∂x1/∂k2≡0`. Con observaciones solo de `x1`, la columna de `k2` del Jacobiano es nula y `k2` no es identificable.

## Corrección respecto de la versión anterior

Antes, `simulate_two_comp` integraba desde `times[0]`; como `t=0` está en el conjunto de validación, el ajuste imponía `X(0.2)=(1,0)`. Con ese error: `θ̂=(0.49601, 0.18402)` (sesgo del 10 % en `k12`), RMSE `0.02043` y `0.01797`, unas 2.5 veces `σ`. La misma corrección está aplicada en la Entrega 7 docente.

## Correspondencia con el simulador

`simulador_calibracion_dinamica.html`: modelo logístico con `y(0)=10`, `r=0.65`, `K=100`, 8 datos y validación en `t=8` y `t=9` (extrapolación). No reproduce las cifras del episodio.
