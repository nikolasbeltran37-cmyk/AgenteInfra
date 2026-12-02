"""Ingesta del corpus: lee PDF/MD/TXT, divide en fragmentos y los guarda en Chroma.

Cada fragmento guarda metadatos: documento y página (PDF) o sección (MD/TXT),
que es lo que permite CITAR la fuente en la respuesta.

Uso:  python -m src.rag.ingest
"""
import os
import re
import time
import chromadb
from openai import RateLimitError
from pypdf import PdfReader
from .. import config, llm

CHUNK = 1800     # caracteres por fragmento (~450 tokens)
OVERLAP = 200


def _chunks(texto):
    i = 0
    while i < len(texto):
        yield texto[i:i + CHUNK]
        i += CHUNK - OVERLAP


def _leer_pdf(path):
    for n, pag in enumerate(PdfReader(path).pages, start=1):
        yield f"p. {n}", (pag.extract_text() or "")


def _leer_texto(path):
    seccion, buf = "inicio", []
    with open(path, encoding="utf-8") as f:
        for linea in f:
            if re.match(r"^#{1,4}\s", linea):
                if buf:
                    yield seccion, "".join(buf)
                seccion, buf = linea.strip("# \n"), []
            else:
                buf.append(linea)
    if buf:
        yield seccion, "".join(buf)


def main():
    os.makedirs(config.CHROMA_DIR, exist_ok=True)
    db = chromadb.PersistentClient(path=config.CHROMA_DIR)
    col = db.get_or_create_collection("corpus")

    ids, docs, metas = [], [], []
    for nombre in sorted(os.listdir(config.CORPUS_DIR)):
        if nombre.lower() == "readme.md":
            continue
        path = os.path.join(config.CORPUS_DIR, nombre)
        if nombre.lower().endswith(".pdf"):
            partes = _leer_pdf(path)
        elif nombre.lower().endswith((".md", ".txt")):
            partes = _leer_texto(path)
        else:
            continue
        for ubicacion, texto in partes:
            for k, frag in enumerate(_chunks(texto.strip())):
                if len(frag.strip()) < 50:
                    continue
                ids.append(f"{nombre}|{ubicacion}|{k}")
                docs.append(frag)
                metas.append({"doc": nombre, "ubicacion": ubicacion})

    if not docs:
        raise SystemExit("No hay documentos en data/corpus/ (PDF, MD o TXT).")

    existing = col.get(include=["documents", "metadatas"])
    existing_by_id = {
        id_: (document, metadata)
        for id_, document, metadata in zip(
            existing["ids"], existing["documents"], existing["metadatas"]
        )
    }
    desired_by_id = {
        id_: (document, metadata)
        for id_, document, metadata in zip(ids, docs, metas)
    }
    ids_to_delete = [
        id_ for id_, current in existing_by_id.items()
        if desired_by_id.get(id_) != current
    ]
    if ids_to_delete:
        col.delete(ids=ids_to_delete)

    pending = [
        (id_, document, metadata)
        for id_, document, metadata in zip(ids, docs, metas)
        if existing_by_id.get(id_) != (document, metadata)
    ]
    if not pending:
        print(f"Fragmentos ya indexados: {len(docs)}")
        return

    ids, docs, metas = map(list, zip(*pending))
    batch_size = 64
    total_batches = (len(docs) + batch_size - 1) // batch_size
    for batch_number, i in enumerate(range(0, len(docs), batch_size), start=1):
        if batch_number > 1:
            print("Esperando 65 s para respetar la cuota de Gemini...", flush=True)
            time.sleep(65)
        lote = slice(i, i + batch_size)
        for intento in range(3):
            try:
                embeddings = llm.embed(docs[lote])
                break
            except RateLimitError:
                if intento == 2:
                    raise
                print("Cuota de Gemini alcanzada; esperando 65 s para reintentar...", flush=True)
                time.sleep(65)
        col.upsert(ids=ids[lote], documents=docs[lote], metadatas=metas[lote],
                   embeddings=embeddings)
        print(f"Lote {batch_number}/{total_batches} indexado.", flush=True)
    print(f"Fragmentos indexados: {len(ids)} de {len(desired_by_id)} pendientes del corpus.")


if __name__ == "__main__":
    main()
