"""Shared helpers for Module 6: the model client, the orders database, the help-center search."""
import json, os, re, sqlite3, pathlib, textwrap
from openai import OpenAI

HERE = pathlib.Path(__file__).parent
client = OpenAI(base_url=os.environ.get("LOCAL_LLM", "http://127.0.0.1:8800") + "/v1", api_key="local")  # real use: OpenAI()
MODEL = "qwen2.5-0.5b-instruct"          # local stand-in; with a real provider, use a real model name
db = sqlite3.connect(HERE / "data" / "northwind.db", check_same_thread=False)

def sections():
    out = []
    for f in sorted((HERE / "kb").glob("*.md")):
        title, *rest = f.read_text().split("\n## ")
        for part in rest:
            head, _, body = part.partition("\n")
            out.append(dict(doc=f.stem, section=head.strip(), text=body.strip()))
    return out
SECTIONS = sections()
_model = None
def embed(texts):                                # the local embedding model from Module 5
    global _model
    if _model is None:
        import logging
        for n in ("sentence_transformers", "huggingface_hub", "httpx"): logging.getLogger(n).setLevel(logging.ERROR)
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    return _model.encode(texts, normalize_embeddings=True, show_progress_bar=False)
_vecs = None

def get_order(order_id: str) -> str:
    row = db.execute("SELECT id, item, total, status, eta FROM orders WHERE id = ?", (order_id.strip().upper(),)).fetchone()
    if not row: return json.dumps({"error": f"no order {order_id}"})
    return json.dumps(dict(zip(["id", "item", "total", "status", "eta"], row)))

def search_help(query: str) -> str:
    global _vecs
    if _vecs is None: _vecs = embed([f"{s['doc']} / {s['section']}\n{s['text']}" for s in SECTIONS])
    best = (_vecs @ embed([query])[0]).argmax()
    s = SECTIONS[best]
    return json.dumps({"source": f"{s['doc']} / {s['section']}", "text": s["text"]})


def show(label, text, width=86, lines=3):        # print long model text wrapped, so it fits a terminal
    print(textwrap.fill(str(text), width, initial_indent=label, subsequent_indent=" " * len(label),
                        max_lines=lines, placeholder=" [...]"))

def cut(text, n): return text if len(text) <= n else text[:n - 3] + "..."
