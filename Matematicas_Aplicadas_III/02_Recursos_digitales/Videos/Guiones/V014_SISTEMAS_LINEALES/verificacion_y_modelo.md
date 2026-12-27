# Verificación y modelo — V014

## Modelo y prueba
- Sistema exacto 3×3: `A=[[0,2,1],[1,1,0],[2,0,1]]`, `x=[1,2,-1]`, `b=[3,3,1]`. Verificar `A@x=b` y factorización `A=P@L@U`.
- Hilbert 12: `H[i,j]=1/(i+j+1)`, `x_true=ones(12)`, `b=H@x_true`; el valor exacto es κ₂≈1.7132×10¹⁶ (np.linalg.cond en doble precisión devuelve ≈1.6×10¹⁶, cifra no fiable porque σ_min≈1.05×10⁻¹⁶ y depende de la biblioteca); en doble precisión se obtiene residuo relativo≈1.14613×10⁻¹⁶ y error hacia delante≈0.12894.
- `np.linalg.matrix_rank(H₁₂)` con la tolerancia por defecto devuelve 11, aunque H₁₂ es definida positiva y de rango 12.
- κ₂ expresa sensibilidad del problema en norma 2; no es el error exacto de toda ejecución.

**Alcance:** los ejemplos y aserciones se reproducen en `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/verificar_calculos.py` y `05_Documentacion_y_archivo/_archivo/V2_2_guiones_y_verificacion/verificacion_numerica/verificar_cifras_V014_V020.py` (rutas relativas a la carpeta del curso). Esto no equivale a ejecutar cada notebook completo ni a validar experimentalmente datos reales.
