# Diagrama de arquitectura

```mermaid
flowchart TD
    U[Usuario en Telegram] -->|long polling| B[bot.py]
    B --> C{classifier.py\nclasifica la pregunta}
    C -->|rag| R[retriever.py\nChroma top-k]
    C -->|herramienta| T[tools/sla.py\nvalida y calcula]
    C -->|directa| D[sin contexto]
    R --> F[fewshot.py\nselecciona ejemplos del banco por tipo]
    T --> F
    D --> F
    F --> L[LLM por API\nredacta la respuesta]
    L --> B
    C --> TR[(traces.jsonl)]
    L --> TR
```
Corpus -> `ingest.py` -> fragmentos con metadatos (documento, página/sección) -> Chroma.
Todo corre en Docker Compose sobre un VPS.
