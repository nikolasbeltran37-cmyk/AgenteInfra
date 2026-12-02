# Comparación con y sin banco de ejemplos

Se ejecutó una vez `python -m eval.run_comparison` después de declarar el criterio en `eval/criterio_comparacion.md` (commit `b7e633d`). Se mantuvieron las mismas preguntas, prompt, modelo y fragmentos recuperados; se añadió una pausa de 20 segundos entre preguntas para reducir el riesgo de límite 429. La tabla califica manualmente las respuestas según el criterio declarado.

| ID | Tipo | Con banco F | E | H | C | Sin banco F | E | H | C |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| cmp-01 | rag | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| cmp-02 | rag | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| cmp-03 | rag | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 |
| cmp-04 | rag | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| cmp-05 | rag | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| cmp-06 | rag | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
| cmp-07 | herramienta | 1 | 1 | 1 | N/A | 0 | 0 | 1 | N/A |
| cmp-08 | herramienta | 1 | 1 | 1 | N/A | 0 | 0 | 1 | N/A |
| cmp-09 | herramienta | 1 | 1 | 1 | N/A | 0 | 0 | 1 | N/A |
| cmp-10 | directa | 0 | 0 | 1 | N/A | 0 | 0 | 1 | N/A |

F = formato; E = estructura; H = uso de herramienta; C = citación. El máximo posible es 36 puntos por versión.

| Versión | F | E | H | C | Total | Porcentaje | Latencia promedio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Con banco | 4/10 | 4/10 | 10/10 | 6/6 | 24/36 | 66.7% | 1.45 s |
| Sin banco | 0/10 | 0/10 | 10/10 | 5/6 | 15/36 | 41.7% | 1.63 s |

Las latencias promedio se calcularon con los diez valores guardados en `eval/resultados_comparacion.json`. En las tres preguntas de cálculo, ambas versiones dieron los valores numéricos correctos de la herramienta SLA; en las otras preguntas ninguna presentó resultados de esa herramienta.

## Diferencias observadas

- **cmp-03:** con banco: `**Superposición de operaciones (Overlap)**` y `- Iniciar una operación (como E/S) ... mejora la utilización general...`; sin banco: `La superposición de operaciones ...` seguido de párrafos y viñetas con asterisco. Ambas versiones citan la página recuperada, pero solo con banco cumple F y E.
- **cmp-07:** con banco: `**Resultado SLA**` y una viñeta con `8.76 h`; sin banco: `Con 99.9% de disponibilidad, el downtime anual máximo permitido es de **8.76 h** [sla, 1].` Ambas dan el resultado correcto; el formato sin banco no cumple F ni E.
- **cmp-06:** con banco: `... red overlay ... está cifrada [nist_800_190_contenedores.pdf, p. 27]`; sin banco: `No encontré esto en el corpus.` El fragmento p. 27 recuperado sí menciona paquetes cifrados, por lo que la citación sin banco no obtiene el punto.

## Resultado guardado

Las respuestas completas y las latencias de cada pregunta están en `eval/resultados_comparacion.json`. No se repitió la comparación.
