import argparse
import json
import sys
from datetime import datetime
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TRACE_PATH = ROOT / "traces" / "traces.jsonl"
COMPARISON_PATH = ROOT / "eval" / "comparacion_10.json"


def load_traces():
    with TRACE_PATH.open(encoding="utf-8") as file:
        return [json.loads(line) for line in file if line.strip()]


def comparison_record_indexes(traces):
    with COMPARISON_PATH.open(encoding="utf-8") as file:
        questions = {item["pregunta"] for item in json.load(file)}

    indexes = set()
    index = 0
    while index + 1 < len(traces):
        first, second = traces[index:index + 2]
        question = first.get("pregunta")
        is_pair = (
            question in questions
            and question == second.get("pregunta")
            and first.get("fewshot") is True
            and second.get("fewshot") is False
            and (datetime.strptime(second["ts"], "%Y-%m-%d %H:%M:%S")
                 - datetime.strptime(first["ts"], "%Y-%m-%d %H:%M:%S")).total_seconds() <= 10
        )
        if is_pair:
            indexes.update((index, index + 1))
            index += 2
        else:
            index += 1
    return indexes


def export(traces, excluded_indexes, title, comparison_count):
    selected = [
        (index, trace) for index, trace in enumerate(traces)
        if index not in excluded_indexes
    ]
    print(f"# {title}\n")
    print(f"Registros incluidos: {len(selected)}")
    print(f"Registros de Telegram: {len(traces) - comparison_count}")
    print(f"Registros de comparación incluidos: {comparison_count - len(excluded_indexes)}")
    print(f"Registros de comparación excluidos: {len(excluded_indexes)}\n")
    for position, (index, trace) in enumerate(selected):
        print(f"## Registro {index + 1:02d} — {trace.get('ts', 'sin fecha')}\n")
        print("```json")
        print(json.dumps(trace, ensure_ascii=False, indent=2))
        print("```")
        if position + 1 < len(selected):
            print()


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Exporta el historial de trazas a Markdown.")
    parser.add_argument(
        "--telegram-only",
        action="store_true",
        help="Excluye los pares de registros de las 10 preguntas de comparación.",
    )
    args = parser.parse_args()

    traces = load_traces()
    comparison_indexes = comparison_record_indexes(traces)
    if args.telegram_only:
        export(traces, comparison_indexes, "Trazas de Telegram", len(comparison_indexes))
    else:
        export(traces, set(), "Borrador de trazas (Telegram y comparación)", len(comparison_indexes))


if __name__ == "__main__":
    main()
