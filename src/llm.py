"""Acceso a la API (chat y embeddings). Compatible con cualquier endpoint estilo OpenAI."""
from openai import OpenAI
from . import config

_client = None


def client() -> OpenAI:
    global _client
    if _client is None:
        _client = OpenAI(api_key=config.OPENAI_API_KEY, base_url=config.OPENAI_BASE_URL)
    return _client


def chat(messages, model=None, temperature=0.2, json_mode=False) -> str:
    kwargs = {"model": model or config.LLM_MODEL, "messages": messages, "temperature": temperature}
    if json_mode:
        kwargs["response_format"] = {"type": "json_object"}
    r = client().chat.completions.create(**kwargs)
    return r.choices[0].message.content


def embed(texts):
    r = client().embeddings.create(model=config.EMBEDDING_MODEL, input=texts)
    return [d.embedding for d in r.data]
