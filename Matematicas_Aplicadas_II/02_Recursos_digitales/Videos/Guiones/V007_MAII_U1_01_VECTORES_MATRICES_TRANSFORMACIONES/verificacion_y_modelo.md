# Verificación matemática y modelos — V007

## Modelos y resultados que aparecen en el guion

- **Escena 1 — La cuadrícula no siempre se mueve igual:** Tα(x,y)=(x,y+αx²), α=0.25. Una recta horizontal y=c se transforma en y=c+αx².
  - Límite o hipótesis: Este mapa es un ejemplo didáctico no lineal. No afirmar que toda transformación no lineal curva todas las rectas ni que toda deformación física sea un mapa de este tipo.
- **Escena 2 — Una prueba más fuerte que la apariencia:** T(2u)≠2T(u) para u=(1,0); por tanto T no es lineal.
  - Límite o hipótesis: Un solo contraejemplo basta para refutar linealidad. No presentar esta comprobación particular como prueba universal de no linealidad sin fijar el vector.
- **Escena 3 — No lineal no significa siempre curvo:** T(x)=Ax+b, b≠0: afín y no lineal como transformación vectorial; T(0)=b≠0.
  - Límite o hipótesis: La traslación preserva rectas y paralelismo; puede enviar una recta a otra recta. No afirmar que toda aplicación no lineal deforma curvando líneas.
- **Escena 4 — Qué significa ser lineal:** T(αu+βv)=αT(u)+βT(v). En particular T(0)=0.
  - Límite o hipótesis: La conservación de rectas se formula para transformaciones lineales; una recta puede colapsar en un punto si la transformación es singular.
- **Escena 5 — Dos vectores bastan para determinar el plano:** A=[[2,1],[1,3]], Ae₁=(2,1), Ae₂=(1,3), Ax=x₁Ae₁+x₂Ae₂.
  - Límite o hipótesis: Las columnas son las imágenes de la base canónica. Mantener explícito que el vector de entrada tiene dos componentes.
- **Escena 6 — La misma cuadrícula: girar, estirar, inclinar:** Rθ=[[cosθ,−sinθ],[sinθ,cosθ]] con θ=π/6; S=diag(2,0.5); H=[[1,1],[0,1]] (la misma cizalla C de la escena 8); Rf=diag(−1,1); P=diag(1,0).
  - Límite o hipótesis: Una rotación preserva longitudes, ángulos y áreas (det Rθ=1); S=diag(2,0.5) cambia longitudes y ángulos pero conserva el área (det S=1); la cizalla conserva el área (det H=1) pero no los ángulos; la reflexión conserva el área e invierte la orientación (det Rf=−1); la proyección anula el área y reduce el rango (det P=0).
- **Escena 7 — El determinante mide cuánto espacio sobrevive:** det(A)=2·3−1·1=5; factor de área=|det(A)|=5. Para P=diag(1,0), det(P)=0.
  - Límite o hipótesis: El determinante es factor de área con signo en R². No usar det pequeño como sustituto del número de condición.
- **Escena 8 — El orden de las reglas importa:** C=[[1,1],[0,1]], D=[[1,0],[1,1]]. CD=[[2,1],[1,1]], DC=[[1,1],[1,2]].
  - Límite o hipótesis: CDx significa C(Dx): primero D, después C. Mostrar los productos calculados en el orden indicado.
- **Escena 9 — Combinar estados y transformarlos son dos operaciones:** w=2u−v=(7,6); Aw=(20,25). Para u=(3,4): ||u||₁=7, ||u||₂=5, ||u||∞=4.
  - Límite o hipótesis: Ejemplo algebraico sin unidades físicas. No confundir similitud coseno con correlación estadística, que se aborda en V008.
- **Escena 10 — Antes de mover la cuadrícula, predice:** Lista de predicciones: T(0), aditividad, homogeneidad, det(A), orientación.
  - Límite o hipótesis: El video prepara el simulador; no lo sustituye ni presenta sus controles como resultados ya observados.

## Estado de verificación

Los cálculos consignados se reproducen con `verificar_calculos_maii_v2.py` (archivado en `05_Documentacion_y_archivo/_paquetes_fuente/Guiones_Matematicas_Aplicadas_II_CORREGIDOS_V2_V007_V013.zip`, carpeta `verificacion_numerica/` del paquete). Esta comprobación numérica independiente no equivale a ejecutar los doce cuadernos completos ni a compilar el sitio MyST.

Los tiempos `provisional_start_145ppm` y `hold_or_read_time` de `storyboard.csv` son provisionales: se calculan con las palabras de narración a 145 palabras/min y deben reemplazarse por marcas de tiempo por palabra (word timestamps) cuando exista la voz aprobada.
