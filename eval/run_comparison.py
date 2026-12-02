"""Corre las 10 preguntas de comparación CON y SIN banco, con los mismos fragmentos recuperados.

Uso: python -m eval.run_comparison
Genera eval/resultados_comparacion.json con las respuestas para calificar según criterio_comparacion.md.
"""
import json
import time
from src.agent.agent import procesar
from src.agent.classifier import clasificar
from src.rag.retriever import recuperar

qs = json.load(open("eval/comparacion_10.json", encoding="utf-8"))
salida = []
for q in qs:
    frags = recuperar(q["pregunta"]) if clasificar(q["pregunta"])["tipo"] == "rag" else None
    con = procesar(q["pregunta"], usar_fewshot=True, fragmentos=frags)
    sin = procesar(q["pregunta"], usar_fewshot=False, fragmentos=frags)
    salida.append({"id": q["id"], "pregunta": q["pregunta"], "tipo": con["tipo"],
                   "con_banco": con["respuesta"], "sin_banco": sin["respuesta"],
                   "latencia_con": con["traza"]["latencia_s"], "latencia_sin": sin["traza"]["latencia_s"]})
    time.sleep(20)
json.dump(salida, open("eval/resultados_comparacion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Listo: eval/resultados_comparacion.json (califica con el criterio declarado)")
