# Verificación matemática y modelos — V009

## Modelos y resultados que aparecen en el guion

- **Escena 1 — Una salida depende de dos controles:** z=f(x,y), f:D⊂R²→R.
  - Límite o hipótesis: Ejemplo conceptual de un campo escalar. No afirmar que el modelo sea una medición térmica real.
- **Escena 2 — El dominio es el mapa donde la función existe:** log(x−y): x>y. f(x,y)=sqrt(4−x²−y²): x²+y²≤4.
  - Límite o hipótesis: El dominio de la raíz incluye el borde donde la salida es cero. El del logaritmo excluye la recta x=y.
- **Escena 3 — La superficie es una respuesta para cada punto:** z=sqrt(4−x²−y²), máximo z=2 en (0,0); z=0 cuando x²+y²=4.
  - Límite o hipótesis: No representar la semiesfera como volumen lleno ni extender la superficie fuera del disco.
- **Escena 4 — Una curva de nivel corta la superficie a una misma altura:** f(x,y)=c ⇒ x²+y²=4−c², 0≤c≤2. Para c=2 el nivel es solo (0,0).
  - Límite o hipótesis: Las curvas de nivel son conjuntos en el plano de entrada; no confundirlas con secciones verticales.
- **Escena 5 — Una función no tiene por qué ser una altura:** F(x,y)=(-y,x); F·(x,y)=0.
  - Límite o hipótesis: Campo vectorial ilustrativo. El producto punto cero confirma ortogonalidad a los radios.
- **Escena 6 — ¿Existe un límite en el punto?:** f(x,y)=xy/(x²+y²), (x,y)≠(0,0). Por y=0: 0. Por y=x: 1/2.
  - Límite o hipótesis: Dos trayectorias con límites distintos prueban que el límite no existe. No definir arbitrariamente el valor en el origen.
- **Escena 7 — Muchos caminos no prueban que el límite exista:** g(x,y)=x²y/(x⁴+y²). Ejes: 0. Por toda recta y=mx: 0. Por y=x²: 1/2.
  - Límite o hipótesis: La expresión se evalúa fuera del origen; las trayectorias demuestran no existencia del límite.
- **Escena 8 — La geometría también depende de cómo miramos:** z=f(x,y); cortes f(x,y₀), f(x₀,y); niveles f(x,y)=c.
  - Límite o hipótesis: Las vistas deben corresponder a la misma función, dominio, escalas y punto seleccionado.
- **Escena 9 — Antes de calcular, aprende a leer el mapa:** Preparación: dominio, superficie, curvas de nivel y punto de evaluación.
  - Límite o hipótesis: No adelantar las derivadas parciales ni llamar gradiente a las pendientes todavía.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
