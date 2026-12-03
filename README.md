# Agente de IA para Infraestructura de TI (Ruta 2: few-shot dinámico)

Agente en Telegram que responde con **RAG** (cita documento y página), ejecuta una **calculadora de disponibilidad/SLA**
y usa **few-shot dinámico** (ejemplos del banco elegidos por tipo de pregunta).

## Estructura
- `src/agent/agent.py` ciclo de decisión · `classifier.py` clasificador · `fewshot.py` selección de ejemplos · `trace.py` trazas
- `src/rag/` ingesta y recuperación (Chroma) · `src/tools/sla.py` herramienta propia · `src/bot.py` Telegram
- `data/corpus/` documentos (+ lista de fuentes) · `data/fewshot_bank.json` banco de ejemplos (>=100)
- `eval/` conjunto de evaluación, comparación y verificación de fuga · `docs/arquitectura.md` diagrama

## Pasos para levantar
1. `cp .env.example .env` y completa `TELEGRAM_BOT_TOKEN` (BotFather) y `OPENAI_API_KEY`.
2. Pon documentos en `data/corpus/` y documenta las fuentes en `data/corpus/README.md`.
3. `pip install -r requirements.txt` y `python -m src.rag.ingest` (con la cuota gratuita de Gemini, los lotes esperan entre sí para respetar el límite de embeddings).
4. Local: `python -m src.bot`  ·  VPS: `docker compose up -d --build` (ejecuta ingesta una vez: `docker compose run --rm agente python -m src.rag.ingest`)
5. Pruebas: `python -m unittest discover -s tests -t .`

## Decisión del agente
Cada pregunta se clasifica en `rag`, `herramienta` o `directa` (LLM con salida JSON y reglas de respaldo si falla).
Según el tipo se recuperan k fragmentos, se ejecuta `sla.ejecutar` (valida entradas) o se responde directo.
El banco se filtra por ese mismo tipo (`FEWSHOT_MODE=clasificacion`, por defecto); `similitud` es opcional para comparar.
En modo clasificación, los ejemplos avanzan de forma rotatoria por tipo para que también lleguen al prompt los casos de error y de respuesta no encontrada.
Cada consulta queda en `traces/traces.jsonl`.

## Separación entre banco de ejemplos y evaluación (declaración)
El banco y las preguntas de evaluación se mantienen en archivos separados y no se copian preguntas del banco a las evaluaciones.
Después de preparar el banco, se revisaron las coincidencias léxicas y las páginas fuente compartidas con los ejemplos RAG;
las preguntas que apuntaban a páginas ya usadas se sustituyeron por otras del corpus.
Ejecuta `python eval/check_leakage.py` y `python eval/check_source_overlap.py` para repetir ambas comprobaciones.

## Evaluación
- Recuperación: se evalúa con **k = 4** (`TOP_K` de `.env`): `python -m eval.run_retrieval_eval 4` → tabla de aciertos.
- Comparación con/sin banco: `python -m eval.run_comparison`, calificada con `eval/criterio_comparacion.md` (declarado antes de medir).
