"""Clasificador de preguntas: decide si se consulta el RAG, se usa la herramienta o se responde directo."""
import json
import re
from .. import config, llm
from ..tools import sla

PROMPT = f"""Eres el enrutador de un agente de Infraestructura de TI. Clasifica la pregunta del usuario.
Responde SOLO un JSON con esta forma:
{{"tipo": "rag" | "herramienta" | "directa", "operacion": null, "args": {{}}}}

Reglas:
- "herramienta": la pregunta pide un CÁLCULO de disponibilidad/SLA (nueves, downtime, serie, paralelo).
  Rellena "operacion" y "args" según estas operaciones:
{sla.DESCRIPCION}
- "rag": pregunta conceptual o técnica que se responde con documentos (arquitectura, redes, virtualización, incidentes, etc.). Incluye preguntas del tipo "¿qué es X?" sobre cualquier concepto o sigla técnica (RAG, SLA, IaaS...), aunque estén en minúsculas o sin tildes.
- "directa": solo saludos, agradecimientos, preguntas sobre qué puedes hacer o temas ajenos a infraestructura de TI.
"""

# Reglas de respaldo por si el modelo devuelve algo inválido (decisión explicable y determinista)
_PALABRAS_CALCULO = re.compile(r"\b(calcula|cu[aá]nto downtime|cu[aá]ntos minutos|en serie|en paralelo|nueves)\b", re.I)
_SALUDO = re.compile(r"^\s*(hola|buenas|gracias|hey|/start|/help)\b", re.I)


def _respaldo(pregunta):
    if _SALUDO.match(pregunta):
        return {"tipo": "directa", "operacion": None, "args": {}, "via": "regla"}
    if _PALABRAS_CALCULO.search(pregunta):
        return {"tipo": "herramienta", "operacion": None, "args": {}, "via": "regla"}
    return {"tipo": "rag", "operacion": None, "args": {}, "via": "regla"}


def clasificar(pregunta: str) -> dict:
    try:
        crudo = llm.chat(
            [{"role": "system", "content": PROMPT}, {"role": "user", "content": pregunta}],
            model=config.CLASSIFIER_MODEL, temperature=0, json_mode=True)
        d = json.loads(crudo)
        if d.get("tipo") not in ("rag", "herramienta", "directa"):
            raise ValueError("tipo inválido")
        d.setdefault("operacion", None)
        d.setdefault("args", {})
        d["via"] = "llm"
        return d
    except Exception:
        return _respaldo(pregunta)
