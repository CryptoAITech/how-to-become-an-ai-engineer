import tiktoken
from nw import docs, by_heading

enc = tiktoken.get_encoding("o200k_base")

def by_tokens(name, text, size=60, overlap=15):
    """Fixed-size chunks: every `size` tokens, each overlapping the previous one by `overlap`."""
    ids = enc.encode(text)
    step = size - overlap
    return [dict(doc=name, text=enc.decode(ids[i:i + size])) for i in range(0, len(ids), step)]

STRATEGIES = {
    "fixed 20 tokens":  lambda: [c for n, t in docs().items() for c in by_tokens(n, t, 20, 0)],
    "fixed 60 tokens":  lambda: [c for n, t in docs().items() for c in by_tokens(n, t, 60, 15)],
    "fixed 250 tokens": lambda: [c for n, t in docs().items() for c in by_tokens(n, t, 250, 0)],
    "by heading":       lambda: [c for n, t in docs().items() for c in by_heading(n, t)],
}
