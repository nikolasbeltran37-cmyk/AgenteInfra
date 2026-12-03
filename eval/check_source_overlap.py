import json
import re


with open("data/fewshot_bank.json", encoding="utf-8") as f:
    banco = json.load(f)

usadas = set()
for ejemplo in banco:
    for documento, ubicacion in re.findall(
        r"\[([^\],]+\.pdf), (p\. \d+)\]", ejemplo.get("contexto", "")
    ):
        usadas.add((documento, ubicacion))

with open("eval/eval_questions.json", encoding="utf-8") as f:
    evaluacion = json.load(f)

choques = [
    pregunta["id"]
    for pregunta in evaluacion
    if (pregunta.get("doc_fuente"), pregunta.get("ubicacion")) in usadas
]

print(
    "Preguntas de evaluación que apuntan a una página ya usada en el banco:",
    choques or "ninguna",
)
