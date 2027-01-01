# Reorganización de los cuadernos de Matemáticas Aplicadas IV (diciembre de 2026)

Los dieciséis cuadernos de la versión anterior se reorganizaron en doce, uno por cada una o dos semanas del calendario, con la misma estructura de encabezado que los cursos I, II y III, prosa académica en lugar de esquemas y un único bloque de ejercicios al final de cada cuaderno. Además de agrupar los contenidos, cada cuaderno se amplió con desarrollos y aplicaciones que la versión anterior no tenía; las cifras del texto se recalcularon con el código del propio cuaderno.

| Cuaderno anterior | Cuaderno actual |
| --- | --- |
| 1. Introducción a las ecuaciones diferenciales ordinarias; 2. Modelos de EDO de primer orden; 4. Ecuaciones lineales de primer orden | 1. Ecuaciones diferenciales: modelos y soluciones |
| 3. Campos de direcciones (y la parte de existencia y unicidad del 2) | 2. Análisis cualitativo: campos de direcciones y línea de fase |
| 6. Sistemas de ecuaciones diferenciales de primer orden | 3. Sistemas de ecuaciones diferenciales de primer orden |
| 5. Aplicaciones de EDO y métodos de orden superior; 8. Método de Euler para sistemas | 4. Métodos numéricos para ecuaciones y sistemas |
| 7. Sistemas lineales planos | 5. Sistemas lineales: autovalores y exponencial de una matriz |
| 9. Estabilidad de sistemas lineales canónicos | 6. Sistemas lineales planos: retratos de fase y estabilidad |
| 10. Sistemas masa–resorte | 7. Sistemas masa–resorte: oscilaciones libres y forzadas |
| 11. Estabilidad numérica, rigidez y métodos implícitos | 8. Estabilidad numérica y rigidez en sistemas lineales |
| 12. Sistemas de ecuaciones diferenciales no lineales; 13. Linealización de sistemas no lineales planos | 9. Sistemas no lineales y linealización |
| 14. Modelos poblacionales no lineales | 10. Modelos poblacionales no lineales |
| 15. Sistemas hamiltonianos, disipativos y funciones de Lyapunov | 11. Sistemas hamiltonianos, energía y bifurcaciones |
| 16. Calibración y validación de modelos dinámicos | 12. Calibración y validación de modelos dinámicos |

Tras la revisión de diciembre de 2026 el curso sigue el sílabo original, centrado en sistemas de ecuaciones diferenciales, con Blanchard, Devaney y Hall como texto guía. La Unidad 1 trata modelos de primer orden, el análisis cualitativo con campos de direcciones y línea de fase (con el teorema de existencia y unicidad enunciado y usado, sin su demostración), la reducción de ecuaciones de orden superior a sistemas y los métodos de un paso. La Unidad 2 trata los sistemas lineales: autovalores, exponencial de una matriz, respuesta a una entrada con la transformada de Laplace para $x'=Ax+Bu$, retratos de fase, el sistema masa–resorte como sistema lineal y la rigidez. La Unidad 3 trata los sistemas no lineales: linealización, ciclos límite, modelos poblacionales, sistemas hamiltonianos, funciones de Lyapunov, bifurcaciones y la calibración determinista de modelos dinámicos. Se retiraron el método de disparo, las iteraciones de Picard y la desigualdad de Gronwall, las ecuaciones de Bernoulli, SINDy, el remuestreo y el control del péndulo invertido.

Las referencias a números de cuaderno se actualizaron en el calendario, la secuencia de cada unidad, el menú del sitio, el mapa de lecturas, los simuladores, los guiones de V021 a V027 y el script `verificar_guiones_IV.py`, que ahora localiza las celdas por su contenido y no por su identificador. El calendario adelanta las semanas de estabilidad lineal y de modelos mecánicos a las de Euler vectorial y rigidez, para seguir el orden de los nuevos cuadernos. Los registros del cierre editorial de la versión de dieciséis cuadernos se conservan en `_archivo/Registros_version_de_16_cuadernos/` con su numeración original.
