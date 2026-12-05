"""Token bucket: each API key may send `rate` requests per minute, with short bursts up to `rate`."""
import math, time

class TokenBucket:
    def __init__(self, rate_per_min, clock=time.monotonic):
        self.rate, self.clock, self.buckets = rate_per_min, clock, {}   # key -> (tokens, last time)

    def _refill(self, key):
        tokens, last = self.buckets.get(key, (self.rate, self.clock()))
        now = self.clock()
        return min(self.rate, tokens + (now - last) * self.rate / 60), now

    def allow(self, key):
        tokens, now = self._refill(key)
        ok = tokens >= 1
        self.buckets[key] = (tokens - 1 if ok else tokens, now)
        return ok

    def retry_after(self, key):                               # seconds until one token is back
        tokens, _ = self._refill(key)
        return max(1, math.ceil((1 - tokens) * 60 / self.rate))
