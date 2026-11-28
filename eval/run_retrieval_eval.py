"""Tabla de recuperación: en cuántas preguntas el fragmento correcto aparece entre los k primeros.

Uso: python -m eval.run_retrieval_eval [k]
Criterio de acierto: algún fragmento recuperado tiene doc == doc_fuente (y ubicacion == ubicacion si se indica).
"""
import json
import sys
from src.rag.retriever import recuperar

k = int(sys.argv[1]) if len(sys.argv) > 1 else 4
qs = json.load(open("eval/eval_questions.json", encoding="utf-8"))
aciertos = 0
filas = []
for q in qs:
    frags = recuperar(q["pregunta"], k)
    ok = any(f["doc"] == q["doc_fuente"] and (not q.get("ubicacion") or f["ubicacion"] == q["ubicacion"]) for f in frags)
    aciertos += ok
    filas.append((q["id"], "sí" if ok else "no"))
print(f"k = {k}\n| id | fragmento correcto en top-{k} |\n|---|---|")
for i, o in filas:
    print(f"| {i} | {o} |")
print(f"\nResultado: {aciertos}/{len(qs)}")
