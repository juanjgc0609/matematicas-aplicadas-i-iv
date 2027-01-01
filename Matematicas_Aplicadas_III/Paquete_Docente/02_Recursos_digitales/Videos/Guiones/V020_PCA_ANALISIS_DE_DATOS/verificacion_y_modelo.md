# Verificación y modelo — V020

## Experimentos reproducibles
- Datos de Cuaderno 11: semilla 14, `X~MVN([1,-1], [[2.5,1.6],[1.6,1.4]])`, 180 filas. Covarianza muestral≈`[[2.232091,1.468689],[1.468689,1.335673]]`; correlación≈.850597; eigenvalores≈[3.319441,.248324]; proporciones≈[.930398,.069602]; PC1≈[−.803706,−.595027] (signo arbitrario); error relativo Frobenius de rango 1≈.263822.
- Tras estandarizar, matriz de correlación: proporciones≈[.925299,.074701]. La estandarización cambia la geometría y no es automática.
- Validación sin fuga del Cuaderno 11, §5: 40×30, 20/20; error de reconstrucción 1,055 (honesto) y 0,853 (con fuga).
- Vigilancia del Cuaderno 11, §4: umbral de Mahalanobis = percentil 99 de los datos de referencia ≈8,23; T² detecta 4 % y Q 94 % de los registros con la descalibración.

**Alcance:** las escenas 8 y 9 se reproducen con el código del Cuaderno 11, §§4 y 5. Las demás se reproducen en `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/verificar_calculos.py` y `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/verificar_cifras_V014_V020.py` (rutas relativas a la carpeta del curso). Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.


## Separación de experimentos
- Experimento A: 180×2, `rng=14`, usado para covarianza, correlación, componentes, reconstrucción y comparación centrado/estandarización.
- Experimento B: 40×30 del §5; el pipeline se ajusta solo con entrenamiento. Sus cifras no se mezclan con las de A.
- Experimento C: seis sensores del §4.1; umbrales empíricos, no universales.
