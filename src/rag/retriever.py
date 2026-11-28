"""Recuperación: devuelve los k fragmentos más cercanos a la pregunta."""
import chromadb
from .. import config, llm

_col = None


def _coleccion():
    global _col
    if _col is None:
        _col = chromadb.PersistentClient(path=config.CHROMA_DIR).get_collection("corpus")
    return _col


def recuperar(pregunta: str, k: int = None):
    k = k or config.TOP_K
    r = _coleccion().query(query_embeddings=llm.embed([pregunta]), n_results=k)
    return [
        {"texto": t, "doc": m["doc"], "ubicacion": m["ubicacion"]}
        for t, m in zip(r["documents"][0], r["metadatas"][0])
    ]
