"""Trazas: cada consulta deja una línea JSON con la decisión del agente."""
import json
import os
import time
from .. import config


def registrar(registro: dict):
    os.makedirs(os.path.dirname(config.TRACE_PATH), exist_ok=True)
    registro = {"ts": time.strftime("%Y-%m-%d %H:%M:%S"), **registro}
    with open(config.TRACE_PATH, "a", encoding="utf-8") as f:
        f.write(json.dumps(registro, ensure_ascii=False) + "\n")
