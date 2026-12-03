# Agente de IA para Infraestructura de TI

Agente de Telegram (`@nikolas_InfraTI_Bot`) que responde preguntas técnicas con RAG y citas de documento y página, calcula disponibilidad/SLA y usa ejemplos few-shot seleccionados dinámicamente.

## Arquitectura

Ver [docs/arquitectura.md](docs/arquitectura.md). El flujo es: Telegram → clasificador (`rag`, `herramienta` o `directa`) → Chroma o calculadora SLA → selección de ejemplos → LLM → respuesta y traza.

| Componente | Tecnología |
|---|---|
| Canal | Telegram con long polling (`python-telegram-bot`) |
| Modelo y embeddings | Gemini por API compatible con OpenAI |
| Base vectorial | Chroma, índice local en `data/chroma/` |
| Despliegue | AWS EC2 `t3.small`, Ubuntu 24.04, Docker Compose |

## Cómo levantarlo

1. Copia `.env.example` a `.env` y configura `TELEGRAM_BOT_TOKEN` y `OPENAI_API_KEY` (la clave de Gemini).
   En PowerShell: `Copy-Item .env.example .env`; en Linux/macOS: `cp .env.example .env`.
2. Instala las dependencias con `pip install -r requirements.txt` usando Python 3.13.
3. El índice existente está en `data/chroma/`. Para regenerarlo desde los PDF de `data/corpus/`, ejecuta `python -m src.rag.ingest`. Las fuentes están listadas en [data/corpus/README.md](data/corpus/README.md).
4. Local: `python -m src.bot`. En el servidor, con `.env` disponible: `docker compose up -d --build`. Compose monta `./data` en el contenedor para que use el índice.
5. Pruebas: `python -m unittest discover -s tests -t .`.

## Lógica de decisión

El clasificador le pide al LLM que elija entre `rag`, `herramienta` y `directa`; si la salida falla, aplica reglas de respaldo.
Cuando es `rag`, recupera cuatro fragmentos de Chroma y redacta con citas de sus fuentes.
Cuando es `herramienta`, `src/tools/sla.py` valida los datos y calcula la disponibilidad; las preguntas `directa` se responden sin consultar el corpus.
Después se seleccionan ejemplos del banco según el tipo, el LLM redacta la respuesta y se registra la traza en `traces/traces.jsonl`.

## Few-shot dinámico

El banco de [data/fewshot_bank.json](data/fewshot_bank.json) contiene 100 ejemplos: 50 `rag`, 30 `herramienta` y 20 `directa`. El modo predeterminado es `FEWSHOT_MODE=clasificacion` con `FEWSHOT_N=3`: los ejemplos rotan entre los del tipo clasificado. `FEWSHOT_MODE=similitud` es una opción alternativa.

## Separación entre banco y evaluación

- Las 17 preguntas de evaluación y las 10 de comparación se guardan separadas del banco.
- Las comprobaciones léxica y de página fuente no detectaron solapamientos: `python eval/check_leakage.py` y `python eval/check_source_overlap.py`.
- Se reemplazaron 11 preguntas de evaluación que compartían página fuente con ejemplos RAG; la comprobación final no encontró coincidencias.

## Evaluación

- **Recuperación:** con criterio estricto de documento y página, k = 4 obtuvo **12/17**; k = 2 obtuvo **11/17** y k = 6, **13/17**. Detalle en [docs/evaluacion.md](docs/evaluacion.md).
- **Comparación con y sin banco:** criterio declarado antes de medir (commit `b7e633d`); con banco **24/36 (66,7 %)** y sin banco **15/36 (41,7 %)**. Detalle en [docs/comparacion.md](docs/comparacion.md).
- La comparación oficial fue una sola corrida de 10 preguntas con temperatura 0,2. Sus resultados corresponden al prompt original; la regla para preguntas generales se corrigió después de medir.

## Trazas

Hay 17 registros de Telegram documentados en [docs/trazas.md](docs/trazas.md), incluida una decisión inicial incorrecta para “Que es rag” y su corrección a `rag`.

## Corpus y organización

El corpus contiene 10 documentos técnicos de acceso abierto. La lista de fuentes está en [data/corpus/README.md](data/corpus/README.md). El código principal está en `src/`, el banco y el índice en `data/`, la evaluación en `eval/`, los informes en `docs/` y las pruebas en `tests/`.
