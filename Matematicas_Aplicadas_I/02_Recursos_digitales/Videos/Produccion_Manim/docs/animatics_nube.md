# Animatics producidos en la nube (diciembre de 2026 y enero de 2027)

Este documento registra qué se construyó fuera del portátil de producción y qué falta unir con los materiales locales (voz, cortinilla, máster). V000 se rehízo completo en enero de 2027 (`videos/V000_derivadas/`), porque sus escenas anteriores correspondían a una versión vieja del guion; de V001 solo se rehízo la escena 9 (`videos/V001_integrales/escenas/v001_cierre.py`), porque las escenas 1 a 8 y su voz siguen vigentes.

## Qué hay en el repositorio

- `src/estudio/estilo.py`: paleta, tipografía y piezas comunes (título en versalitas, ejes, notas, tarjetas, flechas) extraídas de las escenas de V000 y V001, para que todos los episodios compartan el mismo lenguaje visual.
- `src/estudio/narrado.py`: clases `Narrada` y `Narrada3D` (cámara 3D). Cada escena declara `episodio` y `numero`; la narración se lee del guion canónico (`Guiones/<ID>_*/guion.md`, párrafos bajo **Narración** de la escena correspondiente). Las animaciones se sincronizan con `self.cue("frase de la narración")` y la escena termina con `self.cierre()`.
- `videos/V0NN_*/escenas/*.py` (los episodios de los cuatro cursos viven en este mismo proyecto, que comparte entorno y estilo): una clase `E##Nombre` por escena del guion, en el orden del guion. Los valores numéricos que aparecen en pantalla se calculan en el propio archivo o se copian de `verificacion_y_modelo.md` del guion.
- `tools/render_animatic.py`: renderiza todas las escenas de un episodio y las concatena.

## Dos modos de tiempo

1. **Estimado (lo que se hizo en la nube).** Sin audio, la posición de cada frase se estima a 150 palabras por minuto (`ESTUDIO_PPM`), con 0,6 s entre párrafos y 0,8 s de cola. La duración de cada escena queda cerca de la que tendrá con voz, pero no es la definitiva.
2. **Con voz (lo que falta en el portátil).** Si existen `media/audio/<EP>/escena_NN.wav` y `media/audio/<EP>/palabras/escena_NN.json` (lista de objetos `{"word": ..., "start": segundos}` exportada de las marcas por palabra de Fish Audio), la misma escena se re-sincroniza con la voz real sin tocar su código y añade el audio a la pista.

Cada render escribe `media/registro/<EP>/escena_NN.json` con el modo usado, la duración y el retraso de cada cue respecto a su frase. Un retraso mayor que 0,5 s indica que la animación previa dura más que el tramo de voz y conviene acortar su `run_time`.

## Cómo renderizar

Desde `Produccion_Manim`, con el entorno del proyecto:

```
python tools/render_animatic.py V003
python tools/render_animatic.py V003 --calidad h
python tools/render_animatic.py V003 --solo E05PuntoFijo
```

En la nube se usó Manim Community 0.22.1, TeX Live con `dvisvgm` y la fuente Latin Modern Roman (`ESTUDIO_FUENTE`); en el portátil puede usarse la fuente de V000/V001 cambiando esa variable.

## Estado por episodio

| Episodio | Escenas | Duración estimada | Estado |
|---|---|---|---|
| V000 Derivadas: cuando la frecuencia cambia demasiado rápido | 9 | 7 min 1 s | animatic rehecho completo con el guion vigente (enero de 2027), revisado por cuadros; falta toda la voz |
| V001 Integrales: sumar lo que cambia | 9 | escena 9: 43 s | escenas 1 a 8 con voz aprobada; escena 9 rehecha para el Laboratorio 3 (enero de 2027), revisada por cuadros; falta la voz de la escena 9 |
| V002 Sucesiones y aproximaciones | 7 | 5 min 33 s | animatic completo, revisado por cuadros |
| V003 Búsqueda de raíces | 9 | 6 min 36 s | animatic completo, revisado por cuadros |
| V004 Interpolación | 10 | 6 min 46 s | animatic completo, revisado por cuadros |
| V005 Optimización | 9 | 5 min 58 s | animatic completo, revisado por cuadros |
| V006 EDO separables | 9 | 7 min 1 s | animatic completo, revisado por cuadros |
| V007 Transformaciones lineales (II) | 10 | 5 min 44 s | animatic completo, revisado por cuadros |
| V008 Datos, covarianza y sistemas lineales (II) | 9 | 6 min 22 s | animatic completo; escenas 7 a 9 rehechas con la aleta (enero de 2027), revisado por cuadros |
| V009 Funciones de varias variables (II) | 9 | 4 min 41 s | animatic completo, revisado por cuadros |
| V010 Cambio local multivariable (II) | 11 | 5 min 41 s | animatic completo, revisado por cuadros |
| V011 Optimización multivariable (II) | 10 | 6 min 42 s | animatic completo, revisado por cuadros |
| V012 Integrales dobles y triples (II) | 9 | 5 min 3 s | animatic completo, revisado por cuadros |
| V013 Área de superficies y cubatura (II) | 8 | 5 min 10 s | animatic rehecho completo con el nuevo guion (enero de 2027), revisado por cuadros |
| V014 Sistemas lineales y condicionamiento (III) | 8 | 6 min 7 s | animatic completo (enero de 2027), revisado por cuadros |
| V015 Subespacios y ortogonalidad (III) | 8 | 6 min 4 s | animatic completo (enero de 2027), revisado por cuadros |
| V016 Mínimos cuadrados (III) | 8 | 7 min 5 s | animatic completo (enero de 2027), revisado por cuadros |
| V017 Espectro y SVD (III) | 9 | 6 min 22 s | animatic completo (enero de 2027), revisado por cuadros |
| V018 Problemas inversos (III) | 8 | 6 min 35 s | animatic completo (enero de 2027), revisado por cuadros |
| V019 Mínimos cuadrados no lineales (III) | 8 | 6 min 28 s | animatic completo (enero de 2027), revisado por cuadros |
| V020 PCA y análisis de datos (III) | 9 | 7 min 6 s | animatic completo (enero de 2027), revisado por cuadros |
| V021 EDO y problemas de valor inicial (IV) | 8 | 4 min 28 s | animatic completo (enero de 2027), revisado por cuadros |
| V022 Heun, Runge-Kutta y error (IV) | 8 | 4 min 36 s | animatic completo (enero de 2027), revisado por cuadros |
| V023 Sistemas lineales y retratos de fase (IV) | 8 | 4 min 20 s | animatic completo (enero de 2027), revisado por cuadros |
| V024 Rigidez y estabilidad numérica (IV) | 8 | 4 min 37 s | animatic completo (enero de 2027), revisado por cuadros |
| V025 Sistemas no lineales y equilibrios (IV) | 8 | 3 min 58 s | animatic completo (enero de 2027), revisado por cuadros |
| V026 Lyapunov, energía y bifurcaciones (IV) | 9 | 5 min 11 s | animatic completo (enero de 2027), revisado por cuadros |
| V027 Calibración y validación (IV) | 8 | 4 min 16 s | animatic completo (enero de 2027), revisado por cuadros |

## Qué falta unir en el portátil

1. Generar la voz de cada escena con la configuración de V001 (Andrés, Fish Audio) a partir de la narración del guion canónico, y exportar las marcas por palabra al formato de arriba.
2. Volver a renderizar con voz y revisar los cues que queden con retraso.
3. Añadir la cortinilla (`tools/generar_cortinilla.py`) y ensamblar el máster como en `tools/ensamblar_master_v001.py`.
4. Revisión de cuadros y aprobación editorial antes de publicar en `../Finales/`.

Los renders (`media/`) no se versionan; solo las fuentes y este registro.
