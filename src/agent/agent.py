"""Ciclo de decisión del agente (escrito a mano, sin agentes prefabricados).

Flujo:  clasificar -> (rag | herramienta | directa) -> redactar con few-shot -> registrar traza
"""
import time
from .. import config, llm
from ..tools import sla
from . import fewshot, trace
from ..rag import retriever
from .classifier import clasificar

SYSTEM_PROMPT = """Eres un asistente especializado en Infraestructura de TI.
Reglas:
1. Si recibes FRAGMENTOS, responde SOLO con su contenido y cita cada afirmación así: [documento, ubicación].
2. Si recibes FRAGMENTOS y no contienen la respuesta, di: "No encontré esto en el corpus." No inventes.
3. Si recibes un RESULTADO DE HERRAMIENTA, preséntalo con una breve explicación y no lo modifiques.
4. Si no recibes FRAGMENTOS ni herramienta, responde en 1 o 2 frases. Si es un saludo o agradecimiento, responde breve y ofrece ayuda. Si el tema es ajeno a Infraestructura de TI, di en una frase que solo ayudas con ese tema. Explica tus capacidades (consultar el corpus citando la fuente y calcular disponibilidad/SLA) solo si te preguntan qué puedes hacer. No empieces con "¡Hola!" si el usuario no saludó. En estos casos NO digas "No encontré esto en el corpus".
5. Responde en español, estructurado y conciso."""

_banco = None


def _banco_cargado():
    global _banco
    if _banco is None:
        try:
            _banco = fewshot.cargar_banco()
        except FileNotFoundError:
            _banco = []
    return _banco


def _formato_fragmentos(frags):
    return "\n\n".join(f"[{f['doc']}, {f['ubicacion']}]\n{f['texto']}" for f in frags)


def _mensajes_ejemplos(ejemplos):
    """Convierte ejemplos del banco en pares usuario/asistente dentro del prompt."""
    msgs = []
    for e in ejemplos:
        contexto = e.get("contexto", "")
        user = e["pregunta"] if not contexto else f"{contexto}\n\nPREGUNTA: {e['pregunta']}"
        msgs += [{"role": "user", "content": user}, {"role": "assistant", "content": e["respuesta"]}]
    return msgs


def procesar(pregunta: str, usar_fewshot: bool = True, fragmentos=None) -> dict:
    """Procesa una pregunta. `fragmentos` permite fijar los fragmentos (para comparar con/sin ejemplos)."""
    t0 = time.time()
    decision = clasificar(pregunta)
    tipo = decision["tipo"]
    traza = {"pregunta": pregunta, "decision": tipo, "via_clasificador": decision.get("via"),
             "fewshot": usar_fewshot, "fewshot_modo": config.FEWSHOT_MODE if usar_fewshot else None}

    contexto = ""
    if tipo == "herramienta":
        try:
            resultado = sla.ejecutar(decision.get("operacion"), decision.get("args", {}))
            contexto = f"RESULTADO DE HERRAMIENTA (sla): {resultado}"
            traza.update(herramienta=decision.get("operacion"), args=decision.get("args"), resultado=resultado)
        except (ValueError, KeyError, TypeError) as e:
            contexto = f"ERROR DE HERRAMIENTA: {e}. Pide al usuario los datos correctos."
            traza.update(herramienta=decision.get("operacion"), error=str(e))
    elif tipo == "rag":
        frags = fragmentos if fragmentos is not None else retriever.recuperar(pregunta)
        contexto = "FRAGMENTOS:\n" + _formato_fragmentos(frags)
        traza["fragmentos"] = [f"{f['doc']}, {f['ubicacion']}" for f in frags]

    mensajes = [{"role": "system", "content": SYSTEM_PROMPT}]
    if usar_fewshot:
        ejemplos = fewshot.seleccionar(_banco_cargado(), pregunta, tipo)
        mensajes += _mensajes_ejemplos(ejemplos)
        traza["ejemplos_usados"] = [e.get("id") for e in ejemplos]
    mensajes.append({"role": "user", "content": f"{contexto}\n\nPREGUNTA: {pregunta}" if contexto else pregunta})

    respuesta = llm.chat(mensajes)
    traza.update(respuesta=respuesta, latencia_s=round(time.time() - t0, 2))
    trace.registrar(traza)
    return {"respuesta": respuesta, "tipo": tipo, "traza": traza}
