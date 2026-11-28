"""Ingesta del corpus: lee PDF/MD/TXT, divide en fragmentos y los guarda en Chroma.

Cada fragmento guarda metadatos: documento y página (PDF) o sección (MD/TXT),
que es lo que permite CITAR la fuente en la respuesta.

Uso:  python -m src.rag.ingest
"""
import os
import re
import chromadb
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
    try:
        db.delete_collection("corpus")
    except Exception:
        pass
    col = db.create_collection("corpus")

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
    for i in range(0, len(docs), 64):
        lote = slice(i, i + 64)
        col.add(ids=ids[lote], documents=docs[lote], metadatas=metas[lote],
                embeddings=llm.embed(docs[lote]))
    print(f"Fragmentos indexados: {len(docs)}")


if __name__ == "__main__":
    main()
