# Proyecto aplicado

El proyecto integra herramientas de Matemáticas Aplicadas II en un problema de ingeniería, ciencias o análisis de datos. Cada equipo elige y delimita un caso; debe justificar qué parte del curso permite estudiarlo y qué queda fuera del alcance. El proyecto se evalúa como producto integrador, no como laboratorio.

## Líneas posibles

- **Red o campo discretizado:** plantear un sistema lineal grande a partir de balances, como una red de distribución o una placa discretizada, y comparar métodos de solución.
- **Decisión con varias variables:** formular una función objetivo, condiciones o restricciones, y comparar métodos de optimización.
- **Acumulación espacial:** calcular una masa, carga, volumen o área mediante integrales dobles, triples o de superficie.
- **Cubatura con control del error:** calcular una integral sin primitiva con reglas de Gauss o adaptativas y acotar su error.

También se acepta otra propuesta si incluye una pregunta verificable y métodos del curso. No se requiere un conjunto de datos externo: puede usarse un conjunto abierto citado o datos sintéticos cuya generación sea reproducible.

## Hitos y producto

1. **Propuesta:** pregunta, contexto, variables, fuentes o diseño de datos, método previsto y criterio de éxito.
2. **Modelo:** supuestos, unidades, ecuaciones y justificación de por qué el modelo responde la pregunta.
3. **Implementación:** notebook ejecutable, simulador del equipo, datos incluidos o instrucciones de obtención, visualizaciones y verificación independiente de resultados clave.
4. **Análisis:** interpretación contextual, sensibilidad o error, límites del modelo y comparación de al menos una alternativa razonable.
5. **Comunicación:** informe breve y presentación que conduzcan desde la pregunta hasta una conclusión respaldada por evidencia.

## Simulador del proyecto

El proyecto incluye un simulador construido por el equipo, con `ipywidgets` en el cuaderno de Colab o como un applet de GeoGebra enlazado públicamente. Su propósito es que una persona que no conoce el código pueda explorar el modelo y comprobar por sí misma la conclusión del proyecto. El simulador debe incluir al menos un caso de prueba con resultado conocido, que demuestre que calcula lo que dice calcular, y el informe debe explicar qué controles se eligieron y por qué. Un simulador que solo dibuja, sin mostrar las cantidades que sostienen la decisión, no cumple el requisito.

En este curso el simulador permite cambiar los parámetros del modelo, como los coeficientes de un balance, los coeficientes de la función objetivo o la región de integración, y muestra la cantidad que responde la pregunta junto con su sensibilidad o su incertidumbre.

## Criterios de valoración

Se consideran la pertinencia de la pregunta, la corrección del modelo, la reproducibilidad del código, la verificación numérica, la calidad de las visualizaciones, la interpretación de errores o sensibilidad y la claridad de la comunicación. Una ejecución correcta sin interpretación no basta.
