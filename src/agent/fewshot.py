"""Few-shot dinámico: elige ejemplos del banco según la pregunta.

Criterio por defecto: el TIPO de pregunta (rag | herramienta | directa).
Criterio opcional: similitud vectorial (para comparar ambos en la sustentación).

Los pesos del modelo no cambian: los ejemplos se inyectan en el prompt de cada petición.
"""
import json
import math
from .. import config, llm

TIPOS = ("rag", "herramienta", "directa")
_rotacion_por_tipo = {}


def cargar_banco(path=None):
    with open(path or config.BANK_PATH, encoding="utf-8") as f:
        return json.load(f)


def por_clasificacion(banco, tipo, n):
    """Toma n ejemplos del tipo solicitado, avanzando por el banco en cada llamada."""
    candidatos = [e for e in banco if e["tipo"] == tipo]
    if not candidatos or n <= 0:
        return []

    cantidad = min(n, len(candidatos))
    inicio = _rotacion_por_tipo.get(tipo, 0)
    seleccion = [candidatos[(inicio + i) % len(candidatos)] for i in range(cantidad)]
    _rotacion_por_tipo[tipo] = (inicio + cantidad) % len(candidatos)
    return seleccion


def _coseno(a, b):
    num = sum(x * y for x, y in zip(a, b))
    den = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(y * y for y in b))
    return num / den if den else 0.0


def por_similitud(banco, pregunta, n):
    """Criterio opcional: los n ejemplos más parecidos a la pregunta (coseno de embeddings)."""
    vecs = llm.embed([pregunta] + [e["pregunta"] for e in banco])
    q, resto = vecs[0], vecs[1:]
    orden = sorted(range(len(banco)), key=lambda i: _coseno(q, resto[i]), reverse=True)
    return [banco[i] for i in orden[:n]]


def seleccionar(banco, pregunta, tipo, modo=None, n=None):
    modo = modo or config.FEWSHOT_MODE
    n = n or config.FEWSHOT_N
    if modo == "similitud":
        return por_similitud(banco, pregunta, n)
    return por_clasificacion(banco, tipo, n)
