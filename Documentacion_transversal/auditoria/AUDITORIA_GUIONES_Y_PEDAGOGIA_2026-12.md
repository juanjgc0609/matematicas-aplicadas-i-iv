# Auditoría pedagógica y de guiones audiovisuales — Matemáticas Aplicadas I–IV

Fecha: diciembre de 2026. Alcance: los 28 episodios V000–V027 (guion, storyboard, ficha, conceptos visuales, fuentes y verificación), los cuadernos, laboratorios, entregas y simuladores que esos episodios citan, y los catálogos transversales de videos.

## Método

Cada cifra y cada enunciado matemático de los guiones (narración, dirección visual, fórmulas en pantalla y notas de fidelidad) se recalculó de forma independiente con NumPy 2.5.3, SciPy 1.18.1, SymPy 1.14 y mpmath. Después se contrastó cada episodio con el cuaderno, el laboratorio, la entrega y el simulador que cita, y se revisó la narración como texto para locución (síntesis de voz o locutor). Por último se compararon la estructura y el formato de los cuatro cursos entre sí.

## Resultado general

La gran mayoría de las cifras de los 28 guiones se reproducen exactamente. Los problemas encontrados fueron de cinco tipos: errores matemáticos puntuales, dos errores de código en cuadernos que hacían que los videos narraran conclusiones falsas, referencias a materiales que ya no coinciden (numeración antigua de cuadernos y entregas, simuladores equivocados, laboratorios que no contienen la actividad prometida), narraciones no aptas para voz (fórmulas, símbolos y siglas sin glosa) y cuatro formatos distintos de guion y storyboard entre cursos.

## Errores críticos corregidos

| Episodio | Problema | Corrección |
|---|---|---|
| V002 | «casi dos coma ocho millones»: la razón es 2 828 427 | «unos dos coma ocho millones» |
| V004 | «minimizar una suma de residuos» | «la suma de los cuadrados de los residuos» |
| V009 | La recta x=y se dibujaba como parte del dominio de log(x−y) | Borde x²+y²=4 continuo; recta x=y discontinua |
| V017 | El storyboard y la verificación usaban S=[[2,1],[1,2]] (λ=3, 1) mientras la voz narra A=[[3,1],[1,2]] (λ≈1.382, 3.618) | Storyboard y verificación con la matriz del guion |
| V026 | Con h=0.1 y T=200, RK4 conserva la energía unas 90 veces mejor que Störmer–Verlet, lo contrario de lo narrado | Cuaderno 15 con h=0.5 y T=1000; RK4 pierde energía de forma monótona y Verlet la mantiene acotada |
| V027 | El Cuaderno 16 imponía X(0.2)=(1,0) porque integraba desde el primer tiempo de entrenamiento: sesgo del 10 % en k12 y RMSE de 2.5σ | Integración desde t=0; θ̂=(0.45165, 0.17907), RMSE 0.0080/0.0087 ≈ σ |

## Errores de nivel alto corregidos (selección)

- V014: κ₂(H₁₂)≈1.7132×10¹⁶ (valor exacto); la cifra anterior de np.linalg.cond no es fiable en doble precisión.
- V015: pregunta sobre el espacio fila mal formulada; base de un subespacio de rango 1; comparación de Gram–Schmidt con la matriz de Läuchli; simuladores correctos.
- V016: la esfera de la proyección crece desde el dato hasta la primera tangencia (antes «se contraía»).
- V017: semiejes, no ejes, del elipsoide de valores singulares.
- V018: el factor de filtrado de Tikhonov es σ²/(σ²+λ²); σ/(σ²+λ²) es el coeficiente que sustituye a 1/σ. Rótulo corregido también en el Cuaderno 9.
- V020: la covarianza es XcᵀXc/(m−1), no Xc Xcᵀ.
- V011: el ejemplo KKT con objetivo (2,1) tiene la cota activa con multiplicador nulo; el guion lo explica como «activa no es lo mismo que decisiva».
- V007, V008, V009, V011, V013: laboratorios y simuladores citados que no contienen la actividad; numeración de cuadernos actualizada.
- V003: la unicidad se argumenta sin derivadas, porque el episodio pertenece a la Unidad 1; Newton se presenta como adelanto de la Unidad 2.
- V021–V027: entregas mal numeradas, Cuadernos 12–14 en V025, foco y silla en V023, notación del campo en V025, hipótesis de Lyapunov y LaSalle en V026, lectura «k uno dos» en V027.

## Uniformidad aplicada

Los 28 episodios siguen ahora el estándar `Documentacion_transversal/ESTANDAR_GUIONES_Y_STORYBOARDS.md`:

- La misma cabecera de metadatos (curso, unidad, ID, resultado de aprendizaje, cuadernos, laboratorio, entregas, simuladores, estado y locución estimada).
- Las mismas secciones por escena: Narración, Dirección visual, Formulación y datos en pantalla, Fidelidad (más Intención narrativa y Qué debe comprenderse cuando aplican).
- Narración lista para voz: sin fórmulas, símbolos, backticks, comillas ni decimales con punto; siglas y términos en inglés glosados.
- Un único `storyboard.csv` de 16 columnas para todos los cursos (el curso I usaba YAML, dos de ellos inválidos; el curso III tenía columnas desplazadas respecto de su cabecera), con inicio provisional de cada escena a 145 palabras/min y retenciones en segundos.
- Los mismos siete archivos en cada carpeta de episodio; copias de `Paquete_Docente` idénticas a las principales (las del curso I eran versiones anteriores divergentes).
- Catálogos transversales (`MATRIZ_MAESTRA_VIDEOS.csv`, `MATRIZ_TRAZABILIDAD_VIDEOS_LABORATORIOS.csv` y las dos `MATRIZ_GENERAL_VIDEOS_SIMULADORES_LABORATORIOS.csv`) regenerados desde las cabeceras de los guiones.

## Otros arreglos en materiales del curso

- Primera celda de los laboratorios de los cursos III y IV y de las copias docentes del curso II: los saltos de línea se habían perdido y el título, los subtítulos y la lista de videos se mostraban como un solo encabezado.
- Escapes LaTeX rotos en el Laboratorio 3 y el Cuaderno 7 del curso II (\rho, \theta, \times, \nabla, \ne).
- Cuaderno 03 del curso I (resto de la serie geométrica) y Cuaderno 14 del curso I (casos del paso del descenso por gradiente).
- Enlaces rotos de los README de guiones hacia los paquetes fuente.

## Duración estimada de la narración (palabras a 145 palabras/min)

| Curso | Episodios | Palabras por episodio |
|---|---|---|
| I | V000–V006 | 992, 803, 794, 952, 962, 857, 1006 |
| II | V007–V013 | 833, 880, 678, 822, 976, 732, 700 |
| III | V014–V020 | 874, 846, 999, 910, 926, 922, 907 |
| IV | V021–V027 | 635, 640, 611, 656, 558, 752, 593 |

El curso IV es sistemáticamente más corto (unos 4,3 min de voz frente a 6 min en los otros cursos). V006 y V016 rondan los 7 min de voz.

## Segunda fase: laboratorios, entregas y oportunidades de mejora

La primera fase corrigió errores. La segunda atendió oportunidades de mejora con un criterio común: como los estudiantes trabajarán con asistentes de IA, cada actividad debe exigir comprensión en cinco frentes (desarrollo analítico, cálculo numérico, evidencia gráfica, interpretación y argumentación) y una parte de propuesta sobre código, sin volverse interminable ni imposible.

**Laboratorios.** Los seis laboratorios de III y IV, que eran plantillas, se construyeron completos y se ejecutaron sin errores: absorbancia de tres colorantes (condicionamiento), demanda eléctrica horaria (proyecciones y validación temporal), deconvolución térmica y monitoreo con PCA (regularización), paracaidista con apertura (órdenes y eventos), suspensión de un cuarto de vehículo y cinética de Robertson (estabilidad y rigidez) y brote SIR (equilibrios, calibración e identificabilidad). Los tres de II, que eran guías de una celda, se rehicieron con la misma estructura (estimación de la matriz de Markov desde un registro, límite del paso y restricción de Lagrange, Monte Carlo en el cilindro y Sobol). Los de I conservan su contenido; se retiró una celda genérica duplicada, se reparó un encabezado truncado y cada uno termina con un reto verificado (termistor de Steinhart–Hart, decisión robusta, tanque calentado y estabilidad de Euler). Las copias del Paquete_Docente quedan idénticas.

**Menú de los sitios.** En III y IV la primera celda de cada laboratorio había perdido los saltos de línea, de modo que el título del menú era el texto completo de la sección de preparación. Ahora los doce laboratorios tienen títulos cortos; se comprobó con una compilación local de MyST de los cuatro sitios, que no muestra errores salvo la resolución de DOI, que requiere conexión. La misma compilación reveló fórmulas dañadas en el Cuaderno 05 de IV (paréntesis convertidos en signos de dólar), que se repararon.

**Entregas.** Las 28 entregas tienen ahora una sección «Propuesta» con un código corto ejecutable y un requisito nuevo (por ejemplo, detenerse con garantía de error, Newton protegido por bisección, Gram–Schmidt con reortogonalización, Euler implícito con Newton, calibración sin logaritmos de datos ruidosos). Cada propuesta pide predecir la salida, modificar y justificar cada cambio, diseñar una prueba que distinga ambas versiones y señalar un límite. Las de II, III y IV incluyen además un reto aplicado con valores de control verificados (brazo robótico, bicicletas compartidas, pluma de una chimenea, incertidumbre de un tanque, problema de Weber, población junto a un río, sólidos de Steinmetz, termistor, red de tráfico, interferencia de 60 Hz, ley de Kepler, PageRank, Michaelis–Menten, teorema de Green, hora de la muerte, alcance con resistencia, farmacocinética, transición nodo–foco, periodo del péndulo, pesca con cosecha y enfriamiento con ambiente desconocido). Las entregas de I ya tenían un desafío aplicado por entrega. Las soluciones de referencia de los retos de II, III y IV están en `Paquete_Docente/Soluciones_retos_aplicados.ipynb` de cada curso.

**Guiones.** Las notas de fidelidad de V014–V027 ya no llaman plantillas a los laboratorios. Los cierres de V015, V016, V018 y V022–V025 y V027 añaden una frase que remite al laboratorio correspondiente; la duración estimada de la locución se actualizó.

## Decisiones pendientes

1. V003: se dejó en la Unidad 1 con la escena de Newton como adelanto. La alternativa es reubicarlo después de V000.
2. V011: la opción alternativa al ejemplo KKT es cambiar el objetivo a (3,1) en el Cuaderno 8 para mostrar una cota decisiva (λ=4, μ_y=2).
3. V001 conserva el ID legado `VID-MAI-U1-04` aunque pertenece a la Unidad 3.
4. Los scripts de verificación de los cursos I y II siguen solo dentro de los ZIP de `_paquetes_fuente`; los del curso III están en su carpeta de archivo y los del curso IV, en `Guiones/verificacion_numerica/`.
5. Varios simuladores no reproducen el ejemplo de su episodio (V018, V019, V021–V027); los guiones lo declaran, pero ampliar los simuladores daría coherencia completa.
6. Los tiempos del storyboard son provisionales hasta grabar la voz. La escena de cierre de V000 y la escena 9 de V001 deben regrabarse.
7. La rúbrica no cambió de pesos: la propuesta se valora dentro de argumentación y evidencia computacional. Si se quiere darle un peso propio, hay que ajustarlo en la distribución de evaluación de cada curso.
8. Las propuestas sobre código no tienen soluciones de referencia; los retos de II, III y IV sí.
9. El repositorio es público y el Paquete_Docente (soluciones y claves incluidas) se puede leer en GitHub, aunque no se publique en los sitios. Para que los estudiantes no vean las soluciones, ese material debería ir a un repositorio privado.
