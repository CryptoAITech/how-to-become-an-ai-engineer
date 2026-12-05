import numpy as np

rng = np.random.default_rng(7)
# simulated sample, in ms: 920 normal requests + 80 slow ones
fast = rng.normal(400, 60, size=920)
slow = rng.normal(2500, 400, size=80)
lat = np.concatenate([fast, slow])

print(f"requests : {lat.size}")
print(f"mean     : {lat.mean():.0f} ms")
print(f"median   : {np.median(lat):.0f} ms")
print(f"p95      : {np.percentile(lat, 95):.0f} ms")
print(f"p99      : {np.percentile(lat, 99):.0f} ms")
