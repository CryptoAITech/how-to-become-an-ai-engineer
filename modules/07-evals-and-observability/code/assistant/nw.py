"""Shared helpers (copied from Module 5, Project 1): the Northwind help-center knowledge base, a local embedding model, the local LLM."""
import logging, os, re
from functools import lru_cache
from pathlib import Path
from openai import OpenAI

KB = Path(__file__).resolve().parent.parent / "kb"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"     # 384 numbers per text, runs on a CPU, Apache-2.0
client = OpenAI(base_url=os.environ.get("LOCAL_LLM", "http://127.0.0.1:8800") + "/v1", api_key="local")  # real use: OpenAI()
MODEL = "qwen2.5-0.5b-instruct"                            # local stand-in; real use: a real model name

@lru_cache
def _model():
    from sentence_transformers import SentenceTransformer
    for name in ("sentence_transformers", "huggingface_hub"): logging.getLogger(name).setLevel(logging.ERROR)   # quiet cache notices
    return SentenceTransformer(EMBED_MODEL, device="cpu")

def embed(texts):
    return _model().encode(list(texts), normalize_embeddings=True)   # unit length, so dot product = cosine

def docs():
    return {p.stem: p.read_text() for p in sorted(KB.glob("*.md"))}

def by_heading(name, text):
    title = text.splitlines()[0].lstrip("# ")
    out = []
    for part in re.split(r"\n## ", text)[1:]:
        section, body = part.split("\n", 1)
        out.append(dict(doc=name, section=section.strip(), text=f"{title} / {section.strip()}\n{body.strip()}"))
    return out

def chunks():
    return [c for name, text in docs().items() for c in by_heading(name, text)]
