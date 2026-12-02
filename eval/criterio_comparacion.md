# Criterio de comparación

Fecha de declaración: 2 de diciembre de 2026 (antes de correr la comparación).

Se comparan las versiones **con banco de ejemplos** y **sin banco** sobre las mismas 10 preguntas de `eval/comparacion_10.json`. Se mantienen el mismo prompt de sistema, modelo y fragmentos recuperados; la única diferencia es si se incluyen ejemplos del banco.

No se califica el conocimiento factual, que depende del corpus y de los fragmentos recuperados.

## Criterios (1 punto por criterio aplicable)

1. **Formato** (todas las preguntas): la respuesta empieza con un título en negrita (`**...**`) y después presenta al menos una viñeta con guion (`- `).
2. **Estructura** (todas): todo el contenido está en el título o en viñetas; no hay párrafos ni texto suelto. Cada viñeta contiene como máximo una oración.
3. **Uso de la herramienta** (todas): en los cálculos `cmp-07` a `cmp-09`, los valores numéricos y las unidades del resultado coinciden con la herramienta SLA para lo solicitado. En las otras siete respuestas, no se menciona ni se presenta un resultado de esa herramienta.
4. **Citación** (contenido `cmp-01` a `cmp-06`): las afirmaciones factuales incluyen una cita `[documento, p. N]` que coincide con un fragmento realmente recuperado. Si los fragmentos no contienen la respuesta, se acepta únicamente `No encontré esto en el corpus.` sin una cita inventada. No aplica a `cmp-07` a `cmp-10`.

## Cálculo y ejecución

Cada criterio aplicable recibe 0 o 1 por respuesta. El máximo es **36 puntos por versión**: 3 criterios para cada una de las 10 respuestas y el criterio de citación para las 6 preguntas de contenido. Se reporta el porcentaje sobre esos 36 puntos y la latencia promedio de cada versión.

La comparación se ejecuta una sola vez. La temperatura del modelo es 0.2; por ello puede haber pequeñas variaciones entre ejecuciones.
