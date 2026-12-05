"""Answer cache: exact match on the normalised question first, then semantic (a very similar question)."""
import re, time
import numpy as np
from nw import embed

def norm(q): return " ".join(re.findall(r"[a-z0-9]+", q.lower()))   # case and punctuation don't matter

class Cache:
    def __init__(self, ttl_s=3600, threshold=0.97):   # 0.95 gave a wrong answer in lesson 9.4; None = exact only
        self.ttl, self.threshold, self.exact, self.keys, self.vecs = ttl_s, threshold, {}, [], []

    def get(self, q):
        hit = self.exact.get(norm(q))
        if hit and time.time() - hit[0] < self.ttl:
            return hit[1], "exact"
        if self.threshold and self.vecs:
            sims = np.array(self.vecs) @ embed([q])[0]          # cosine: the vectors are unit length
            i = int(sims.argmax())
            t, value = self.exact[self.keys[i]]
            if sims[i] >= self.threshold and time.time() - t < self.ttl:
                return value, f"semantic {sims[i]:.2f}"
        return None, None

    def put(self, q, value):
        k = norm(q)
        if self.threshold and k not in self.exact:          # embed only when semantic matching is on
            self.keys.append(k); self.vecs.append(embed([q])[0])
        self.exact[k] = (time.time(), value)
