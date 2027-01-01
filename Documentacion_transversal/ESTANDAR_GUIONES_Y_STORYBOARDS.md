# Estándar común de guiones y storyboards (V000–V027)

Este estándar rige los siete archivos de cada carpeta de episodio en `02_Recursos_digitales/Videos/Guiones/` de los cuatro cursos: `README.md`, `guion.md`, `storyboard.csv`, `conceptos_visuales.md`, `ficha.md`, `fuentes_y_alcance.md` y `verificacion_y_modelo.md`. La copia de cada carpeta en `Paquete_Docente/` es idéntica a la principal.

## 1. guion.md — estructura obligatoria (orden fijo)

```
# V0NN — <Título>

**Curso:** Matemáticas Aplicadas <I|II|III|IV>  
**Unidad:** U<n>  
**ID curricular:** `VID-MA<...>-U<n>-<nn>`  
**Resultado de aprendizaje:** RA<n>  
**Cuadernos:** Cuaderno 05; Cuaderno 08 (numeración actual, dos dígitos, con nombre corto si ayuda)  
**Laboratorio:** Laboratorio <n> — <título> (o "No aplica")  
**Entregas:** Entrega <n> — <título> (o "No aplica")  
**Simuladores:** `simulador_x.html` (solo archivos que existan en 02_Recursos_digitales/Simuladores_y_herramientas/SIP/)  
**Estado:** <estado editorial>  
**Locución estimada:** <N> palabras; <M,MM> min a 145 palabras/min (sin pausas ni retenciones; no es la duración final del video).

> Solo los párrafos bajo **Narración** se pronuncian. Todo lo demás son instrucciones de producción.

## Pregunta narrativa

<párrafo>

## Propósito didáctico

<párrafo>   (1–2 frases)

## Escena 1 — <Título>

**Intención narrativa**          (opcional)

**Narración**

<párrafos hablados>

**Dirección visual**

<texto>

**Formulación y datos en pantalla**

<texto>

**Qué debe comprenderse**        (opcional)

**Fidelidad**

<texto>

## Escena 2 — ...

## Notas de fidelidad y límites     (sección final; subsecciones ### para continuidad, alcance, materiales y notas de locución)
```

Reglas:
- Encabezados de escena siempre `## Escena N — Título` (N sin cero a la izquierda, raya «—» U+2014). Sin `### Escena`, sin "Escena 01.".
- Etiquetas canónicas en negrita en línea propia, sin dos puntos: **Narración**, **Dirección visual**, **Formulación y datos en pantalla**, **Fidelidad**, **Intención narrativa**, **Qué debe comprenderse**. 
- Toda escena tiene las cuatro secciones obligatorias (Narración, Dirección visual, Formulación y datos en pantalla, Fidelidad) con contenido real; no se admiten marcadores vacíos.
- Cabecera de metadatos: cada línea termina en dos espacios (salto de línea Markdown); nada de `<br>` ni de metadatos encadenados con «·».

### Narración lista para voz (TTS o locutor)
- Sin comillas « » envolviendo párrafos, sin negritas, sin backticks, sin fórmulas ni símbolos (³ ² − = ≈ λ σ ∂ ‖ ‖ √ subíndices), sin decimales con punto: todo escrito como se dice en español de Colombia ("x al cubo menos x menos uno igual a cero", "cero coma veinticinco", "erre tres", "lambda").
- Variables de una letra que se confunden al oído: "equis", "ye", "zeta", "erre", "ene", "pe" cuando el contexto lo pida (especialmente "y" variable frente a la conjunción).
- Siglas: primera mención expandida o glosada ("descomposición en valores singulares, conocida por su sigla en inglés, ese uve de"); después la sigla deletreada si es necesario. Términos en inglés (not-a-knot, pitchfork, SciPy) con glosa.
- Números de cuaderno/laboratorio/entrega en palabras ("Laboratorio uno").
- Nada de marcas de producción dentro de la narración ([PAUSA REAL], etc.); si hay pausas intencionales, van en **Dirección visual** como "Pausa de predicción de ~2 s tras «…»".
- La línea **Locución estimada** cuenta solo las palabras bajo **Narración** y se recalcula tras cada cambio de texto hablado.

## 2. storyboard.csv — esquema único (UTF-8 con BOM, separador coma, comillas estándar, una fila por escena, mismo orden y número que las escenas del guion)

Columnas, en este orden exacto:

scene_id,scene_title,narrative_function,spoken_anchor,voice_entry_anchor,provisional_start_145ppm,visual_state_before,visible_action_and_transform,camera_and_composition,mathematical_meaning,formula_or_data,position_and_safe_zone,hold_or_read_time,exit_transition,technique,fidelity_check

- scene_id: S01, S02, …
- scene_title: título de la escena tal como en el guion.
- narrative_function: para qué sirve la escena en el arco (1 frase).
- spoken_anchor: primera oración completa de la narración de la escena (texto exacto, tal como queda tras las correcciones de voz).
- voice_entry_anchor: frase exacta (3–8 palabras, copiada literal de la narración de esa escena) en la que entra la acción visual principal. Debe existir literalmente en la narración.
- provisional_start_145ppm: m:ss acumulado desde el inicio del episodio, calculado con las palabras de narración a 145 palabras/min. Es provisional hasta tener marcas de tiempo reales de la locución grabada.
- visual_state_before / visible_action_and_transform / camera_and_composition: concretos y animables (objetos, ejes y rangos, colores/roles si existen, qué entra y en qué orden). Nada genérico repetido en todas las filas.
- mathematical_meaning: qué debe inferir el espectador.
- formula_or_data: fórmulas y cifras exactas que aparecen en pantalla (verificadas).
- position_and_safe_zone: ubicación en cuadro y zona segura.
- hold_or_read_time: segundos concretos (p. ej. "3 s tras la fórmula; total escena ≈ 42 s de voz").
- exit_transition: estado final y cómo enlaza con la escena siguiente (debe ser coherente con la escena siguiente real).
- technique: técnica candidata (Manim, Manim 3D, gráfico de datos, etc.).
- fidelity_check: advertencias de fidelidad de la escena.
- Ningún campo cortado a media palabra; ningún campo vacío.

## 3. Coherencia
- Cada cifra que aparece en narración o en pantalla se reproduce con el script o la celda citados en `verificacion_y_modelo.md`, con versión de SciPy declarada.
- Toda referencia a cuadernos, laboratorios, entregas y simuladores debe corresponder a archivos y contenidos que existen hoy en el curso (numeración actual).
- La narración no atribuye a un laboratorio, simulador o cuaderno una actividad que ese recurso no contiene.
- Las correcciones de dirección visual/fórmula/fidelidad se replican en storyboard.csv, conceptos_visuales.md, verificacion_y_modelo.md y ficha.md cuando esos archivos repiten el dato.
- ficha.md: actualizar conteo de palabras/locución, cuadernos, simuladores, entregas.
