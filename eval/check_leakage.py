"""Verifica que ninguna pregunta de evaluación/comparación esté (literal o casi) en el banco de ejemplos.

Uso: python eval/check_leakage.py [umbral]   (umbral Jaccard por defecto 0.6)
Sale con código 1 si encuentra coincidencias. Es un apoyo: igual revisa a mano las reformulaciones.
"""
import difflib
import json
import re
import sys

umbral = float(sys.argv[1]) if len(sys.argv) > 1 else 0.6


def norm(t):
    return re.sub(r"[^a-záéíóúñü0-9 ]", "", t.lower()).strip()


def jaccard(a, b):
    A, B = set(norm(a).split()), set(norm(b).split())
    return len(A & B) / len(A | B) if A | B else 0


banco = json.load(open("data/fewshot_bank.json", encoding="utf-8"))
evals = json.load(open("eval/eval_questions.json", encoding="utf-8")) + \
        json.load(open("eval/comparacion_10.json", encoding="utf-8"))

problemas = 0
for q in evals:
    for e in banco:
        j = jaccard(q["pregunta"], e["pregunta"])
        r = difflib.SequenceMatcher(None, norm(q["pregunta"]), norm(e["pregunta"])).ratio()
        if j >= umbral or r >= 0.8:
            problemas += 1
            print(f"POSIBLE FUGA: {q['id']} ~ {e['id']} (jaccard={j:.2f}, ratio={r:.2f})")
print(f"Banco: {len(banco)} ejemplos | Evaluación+comparación: {len(evals)} preguntas")
if len(banco) < 100:
    print("AVISO: el banco tiene menos de 100 entradas (mínimo exigido).")
print("Sin coincidencias detectadas." if not problemas else f"{problemas} coincidencias.")
sys.exit(1 if problemas else 0)
