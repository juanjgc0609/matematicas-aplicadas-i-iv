# V013 — Área de superficies e integración numérica en varias dimensiones

**Curso:** Matemáticas Aplicadas II  
**Unidad:** U3  
**ID curricular:** `VID-MAII-U3-02`  
**Resultado de aprendizaje:** RA5  
**Cuadernos:** Cuaderno 12 — Área de superficies e integración numérica en varias dimensiones  
**Laboratorio:** Laboratorio 3 — Masa de un lote cilíndrico con densidad variable  
**Entregas:** Entrega 7 — Integrales triples, cambio de variables y área de superficies  
**Simuladores:** `simulador_superficies_cubatura.html`  
**Estado:** Guion editorial corregido, pendiente de aprobación; sin voz, animatic, escenas ni render  
**Locución estimada:** 754 palabras; 5,20 min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).  

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

¿Cómo se mide el área de una superficie curva y cómo se calcula con precisión una integral doble que no tiene primitiva?

## Propósito didáctico

Parametrizar superficies, deducir el elemento de área con el producto cruz, integrar cantidades sobre superficies, aplicar reglas de producto de Gauss–Legendre, reconocer el costo n^d de la dimensión y quitar singularidades con un cambio de variables.

## Escena 1 — ¿Cuánta membrana lleva una cubierta curva?

**Intención narrativa**

Plantear una pregunta de ingeniería que la planta sola no responde.

**Narración**

Un estadio se cubre con una membrana en forma de silla de montar. Su planta es un cuadrado de veinte metros de lado: cuatrocientos metros cuadrados. ¿Alcanzan cuatrocientos metros cuadrados de tela? La superficie sube en dos esquinas y baja en las otras dos, así que mide más que su sombra. Pero ¿cuánto más? Para responder necesitamos dos cosas: una manera de medir el área de una superficie curva y una manera de calcular integrales que no tienen primitiva.

**Dirección visual**

Vista aérea de la planta cuadrada, que se levanta hasta el paraboloide hiperbólico z=xy/20. Su sombra queda en el suelo. Una etiqueta «400 m²» se apoya en la sombra y un signo de pregunta en la superficie. Pausa de predicción de ~2 s tras «¿Alcanzan cuatrocientos metros cuadrados de tela?».

**Formulación y datos en pantalla**

z=xy/c con c=20 m sobre [−10,10]² m; planta 400 m².

**Qué debe comprenderse**

El área de una superficie inclinada es mayor que la de su proyección; hay que medirla, no suponerla.

**Fidelidad**

Cubierta del Cuaderno 12, §4. La respuesta numérica se da en la escena 5.

## Escena 2 — Dos parámetros para describir una superficie

**Intención narrativa**

Introducir la parametrización y los vectores tangentes y normal.

**Narración**

Una curva se describe con un parámetro; una superficie necesita dos. En una antena parabólica usamos la distancia al centro y el ángulo. Si fijamos el ángulo y movemos la distancia, el punto recorre una curva sobre la antena, y su velocidad es un vector tangente. Si fijamos la distancia y movemos el ángulo, obtenemos otro. Esos dos vectores generan el plano tangente, y su producto cruz es perpendicular a la superficie.

**Dirección visual**

La antena z=(x²+y²)/(4f) aparece con su malla de curvas de radio constante y de ángulo constante. Un punto recorre primero una curva radial y luego una circular, dejando las flechas r_ρ y r_θ. El producto cruz N aparece perpendicular, y un pequeño plano tangente se apoya en el punto.

**Formulación y datos en pantalla**

r(ρ,θ)=(ρcosθ, ρsenθ, ρ²/(4f)), f=1,2 m, a=1,5 m; N=r_ρ×r_θ; para una gráfica, N=(−f_x,−f_y,1).

**Qué debe comprenderse**

Una parametrización convierte la superficie en una región del plano de parámetros; el producto cruz da la dirección normal.

**Fidelidad**

En el vértice ρ=0 el vector r_θ se anula: es un defecto de las coordenadas polares, no de la superficie.

## Escena 3 — El área es una suma de paralelogramos

**Intención narrativa**

Deducir el elemento de área y calcular áreas conocidas.

**Narración**

Un rectángulo pequeño del plano de parámetros se convierte en un trozo curvo de la antena, casi un paralelogramo con lados r sub u por delta u y r sub v por delta v. Su área es la norma del producto cruz por el área del rectángulo. Sumamos y refinamos, y obtenemos una integral doble. El factor de la norma cumple el mismo papel que el jacobiano en un cambio de variables: mide cuánto estira la parametrización. En la esfera recupera cuatro pi erre al cuadrado. La antena tiene siete coma setenta y dos metros cuadrados de superficie reflectora, un nueve por ciento más que su apertura plana.

**Dirección visual**

El rectángulo de parámetros se divide en celdas; una celda se ilumina y su imagen sobre la antena se muestra como un paralelogramo tangente. Las celdas se multiplican y la suma se actualiza hasta estabilizarse en 7,72 m². Al lado, una esfera con su elemento de área R²senφ.

**Formulación y datos en pantalla**

A=∬_D‖r_u×r_v‖du dv; esfera: dS=R²senφ dφ dθ, A=4πR²; antena: A=(8πf²/3)[(1+a²/(4f²))^{3/2}−1]≈7,7195 m²; apertura πa²≈7,0686 m² (+9,2 %).

**Qué debe comprenderse**

El elemento de área dS=‖r_u×r_v‖du dv mide el estiramiento local de la parametrización.

**Fidelidad**

Fórmula cerrada de la antena y valor numérico del Cuaderno 12, §2; el área no depende de la parametrización elegida.

## Escena 4 — Integrar sobre una superficie: el casco de un tanque

**Intención narrativa**

Extender el área a la integral de una cantidad distribuida sobre la superficie.

**Narración**

Si la superficie tiene una densidad, la misma construcción da su masa: se multiplica cada trozo de área por la densidad. Un casco de acero de dos metros de radio cuyo espesor crece de cuatro milímetros en la cima a ocho en el borde pesa mil doscientos noventa y dos kilogramos. Si usáramos el espesor promedio, seis milímetros, obtendríamos mil ciento ochenta y cuatro. ¿Por qué no coinciden? Porque el elemento de área crece hacia el borde, justo donde el acero es más grueso. Y el centro de masa baja de un metro a noventa y dos centímetros, un dato decisivo al izar el tanque.

**Dirección visual**

El casco semiesférico aparece coloreado por espesor, claro en la cima y oscuro en el borde. Bandas de igual altura muestran que las del borde tienen más área. Dos barras comparan 1292 kg con 1184 kg. Un punto marca el centro de masa, que baja de 1,00 m a 0,92 m. Pausa de ~2 s tras «¿Por qué no coinciden?».

**Formulación y datos en pantalla**

M=∬_S δ dS; R=2 m, acero 7850 kg/m³, espesor de 4 a 8 mm; M≈1291,6 kg frente a 1183,8 kg; z̄≈0,917 m frente a R/2=1 m.

**Qué debe comprenderse**

Promediar el integrando no equivale a integrar: el peso del elemento de área cambia el resultado.

**Fidelidad**

Casco del Cuaderno 12, §3. No es un tanque real; el espesor lineal en φ es un supuesto del ejemplo.

## Escena 5 — Cuando no hay primitiva: reglas de producto

**Intención narrativa**

Comparar Gauss–Legendre y el trapecio en el área de la cubierta.

**Narración**

El área de la cubierta es una integral doble sin primitiva elemental. Una regla de producto aplica una regla de una variable en cada dirección. Con la regla de Gauss de cuatro por cuatro, dieciséis evaluaciones, el error ya es de cuatro diezmilésimas de metro cuadrado. La regla del trapecio con mil ochenta y nueve evaluaciones todavía se equivoca en cinco centésimas. La cubierta mide cuatrocientos treinta y uno coma seis metros cuadrados, casi un ocho por ciento más que su planta. Para funciones suaves, la elección de la regla importa más que el número de puntos.

**Dirección visual**

La cubierta con nodos de Gauss, agrupados hacia los bordes, frente a la malla uniforme del trapecio. Una gráfica log-log del error contra el número de evaluaciones: la curva de Gauss cae en picada y la del trapecio baja con pendiente −1 en evaluaciones (un factor cuatro por cada duplicación de nodos por eje).

**Formulación y datos en pantalla**

A=∬√(1+(x²+y²)/c²)dA≈431,6148 m²; Gauss 4×4 (16 evaluaciones): error ≈3,9×10⁻⁴; Gauss 8×8: ≈1,1×10⁻⁹; trapecio 33×33 (1089): error ≈5,6×10⁻².

**Qué debe comprenderse**

La regla de Gauss aprovecha la suavidad y converge mucho más rápido que el trapecio, que es de orden dos.

**Fidelidad**

Errores respecto de una referencia calculada con dblquad y tolerancia 10⁻¹³, como en el Cuaderno 12, §4.

## Escena 6 — El precio de la dimensión

**Intención narrativa**

Cuantificar el crecimiento n^d de las reglas de producto.

**Narración**

Una regla de producto con n nodos por eje cuesta n a la d evaluaciones. Con cuatro nodos, en dos dimensiones son dieciséis y en tres, sesenta y cuatro. En seis dimensiones serían cuatro mil noventa y seis, y en diez, más de un millón. Ese crecimiento se llama la maldición de la dimensión. En dos y tres variables, las dimensiones de este curso, las reglas de producto son excelentes; en muchas variables se necesitan otras técnicas, que se estudian en cursos posteriores.

**Dirección visual**

Una cuadrícula de 4×4 puntos se extruye a un cubo de 4×4×4 y luego a una tabla simbólica de contadores para d=6 y d=10; no se intenta dibujar seis dimensiones. Los contadores crecen con una barra en escala logarítmica.

**Formulación y datos en pantalla**

n^d evaluaciones; con n=4: 16, 64, 4096 y 1 048 576 para d=2, 3, 6 y 10; con n=10 y d=10: 10¹⁰.

**Qué debe comprenderse**

El costo de las reglas de producto crece exponencialmente con la dimensión.

**Fidelidad**

No desarrollar métodos alternativos; basta con decir que hay otras técnicas fuera del alcance del curso.

## Escena 7 — Mirar el integrando antes de aumentar puntos

**Intención narrativa**

Mostrar que una singularidad arruina la convergencia y que un cambio de variables la quita.

**Narración**

La integral de uno sobre la distancia al origen en el cuadrado unidad existe, pero el integrando es infinito en una esquina. ¿Bastará con aumentar los nodos? Con sesenta y cuatro por sesenta y cuatro, la regla de Gauss todavía se equivoca en la cuarta cifra. En coordenadas polares, el factor r del jacobiano cancela la singularidad y la integral doble se reduce a una de una variable, que se calcula con precisión de máquina. Antes de gastar más puntos, conviene quitarle al integrando lo que lo hace difícil.

**Dirección visual**

El cuadrado unidad con una superficie que se dispara en el origen. Nodos de Gauss cada vez más densos; el error se estanca alrededor de 10⁻⁴. Luego el cuadrado se parte en dos triángulos por la diagonal, aparecen r y θ, el factor r cancela 1/r y la gráfica se vuelve plana. Pausa de ~2 s tras «¿Bastará con aumentar los nodos?».

**Formulación y datos en pantalla**

∬_{[0,1]²}(x²+y²)^{−1/2}dA=2ln(1+√2)≈1,762747; Gauss 64×64: error ≈1,0×10⁻⁴; en polares: 2∫_0^{π/4}secθ dθ, error del orden de 10⁻¹⁶.

**Qué debe comprenderse**

Un cambio de variables bien elegido vale más que miles de nodos cuando el integrando es singular.

**Fidelidad**

Ejemplo del Cuaderno 12, §4.2; la integral impropia converge, y solo se calcula numéricamente.

## Escena 8 — La cúpula bajo el sol

**Intención narrativa**

Cerrar con una integral de superficie aplicada y transferir al simulador y al laboratorio.

**Narración**

Cada trozo de una cúpula recibe del sol una potencia proporcional al coseno entre su normal y la dirección del sol, y nada si le da la espalda. La potencia total es una integral de superficie. Con el sol en el cenit, la cúpula recibe lo mismo que su base plana, doscientos ochenta y tres kilovatios. Con el sol a treinta grados recibe el setenta y cinco por ciento, y a diez grados todavía casi el sesenta por ciento, porque su costado mira al sol. En el simulador de superficies y cubatura puedes refinar la malla de parámetros y comparar reglas. En el Laboratorio tres llevarás estas reglas a una integral triple: la masa de un lote cilíndrico con densidad variable.

**Dirección visual**

La cúpula semiesférica con un sol que baja del cenit hacia el horizonte. Los trozos se iluminan según n·s y los que dan la espalda quedan oscuros. Una curva traza la fracción (1+sen e)/2 contra la elevación, con puntos en 90°, 30° y 10°. Rótulo final: «Simulador de superficies y cubatura · Laboratorio 3: masa de un lote cilíndrico».

**Formulación y datos en pantalla**

P=I_0∬_S max(0,n·s)dS; R=10 m, I_0=900 W/m²; πR²I_0≈282,7 kW; P/(πR²I_0)=(1+sen e)/2: 1; 0,75; 0,587 para e=90°, 30°, 10°.

**Qué debe comprenderse**

Una integral de superficie suma una cantidad que depende de la orientación de cada trozo.

**Fidelidad**

Radiación directa únicamente, sin difusa ni sombras; la fórmula (1+sen e)/2 es la del Cuaderno 12, §5 y se verifica numéricamente allí.

## Notas de fidelidad y límites

### Criterio de narración

La voz plantea una pregunta, deja que la representación visual haga trabajo intelectual y formula la matemática cuando la necesita. Las preguntas al espectador abren pausas reales de predicción; cuando una escena las necesita, la duración orientativa se anota en **Dirección visual** y se ajustará con la voz grabada. Los ejemplos se identifican como matemáticos o sintéticos cuando corresponda.

### Continuidad entre escenas

El objeto central, las variables, los ejes y las convenciones de notación deben permanecer consistentes. No cambiar escalas visuales para producir un efecto dramático que distorsione la interpretación. Las fórmulas se introducen junto al fenómeno que explican, no como una diapositiva separada.

### Alcance de esta versión

Este documento es un guion de etapa editorial. Las indicaciones visuales describen qué debe comprender el estudiante y qué acción podría comunicarlo; la cámara, los tiempos y la técnica del storyboard son propuestas provisionales, calculadas a 145 palabras/min, y no fijan keyframes ni producción aprobada. No se han grabado voces ni creado escenas, animatics o renders.
