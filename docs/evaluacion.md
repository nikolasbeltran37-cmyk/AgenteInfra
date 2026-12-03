# Evaluación de recuperación (top-k)

La recuperación se evalúa con **k = 4**, el valor de `TOP_K` configurado para el proyecto. El script marca acierto solo si entre los k fragmentos aparece el documento y la página anotados en la pregunta.

Comando ejecutado: `python -m eval.run_retrieval_eval 4`

| ID | Fragmento correcto en top-4 |
|---|---|
| ev-01 | no |
| ev-02 | sí |
| ev-03 | sí |
| ev-04 | sí |
| ev-05 | no |
| ev-06 | sí |
| ev-07 | sí |
| ev-08 | sí |
| ev-09 | sí |
| ev-10 | no |
| ev-11 | sí |
| ev-12 | sí |
| ev-13 | sí |
| ev-14 | sí |
| ev-15 | no |
| ev-16 | sí |
| ev-17 | no |

**Resultado: 12/17**

## Análisis de las fallas con k = 4

- **ev-01:** recuperó el documento correcto, pero las páginas principales fueron 17–18 y 39, no la p. 7 anotada. Esos fragmentos hablan de contenedores y del sistema operativo host en general; la recomendación específica de usar un host mínimo aparece en p. 7.
- **ev-05:** los resultados fueron páginas 5, 6 y 8 del documento de Raft, relacionadas con elecciones y sus propiedades. La regla de concesión del voto está en la tabla `RequestVote` de p. 4, cuyo texto extraído tiene formato compacto.
- **ev-10:** el primer resultado fue la p. 31 del mismo documento, donde se explica con detalle por qué las herramientas tradicionales pueden pasar por alto vulnerabilidades de contenedores. El criterio exige la p. 7 anotada, así que el fragmento temáticamente útil de otra página no cuenta como acierto.
- **ev-15:** el top-4 trajo las páginas 44–46 y 49, pero no la p. 43 anotada. Además, la definición de IAL aparece en p. 44 y la de AAL en p. 46; la respuesta esperada reúne contenido de dos páginas y la ubicación registrada no parece señalar esas definiciones. Con k = 6 el script sí cuenta la p. 43, aunque allí se trata el nivel de impacto efectivo; el criterio comprueba documento y página, no la coincidencia semántica de la respuesta.
- **ev-17:** recuperó páginas 20–22 y 31 del mismo documento, con contenido sobre microsegmentación y movimiento lateral, pero no la p. 6 anotada, que resume esas técnicas en una tabla.

## Comparación opcional de k

| k | Aciertos |
|---:|---:|
| 2 | 11/17 |
| 4 | 12/17 |
| 6 | 13/17 |

Las cifras reflejan las páginas objetivo registradas en las preguntas; no se modificaron preguntas ni documentos para mejorar el resultado.
