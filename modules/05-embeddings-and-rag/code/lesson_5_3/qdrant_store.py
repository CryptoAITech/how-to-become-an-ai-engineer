import time
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams
from nw import chunks, embed

qd = QdrantClient(path="qdrant_data")                 # local mode, on disk; real use: QdrantClient(url=...)
if qd.collection_exists("help"): qd.delete_collection("help")
qd.create_collection("help", vectors_config=VectorParams(size=384, distance=Distance.COSINE))

cs = chunks()
points = [PointStruct(id=i, vector=v.tolist(), payload=dict(doc=c["doc"], section=c["section"], body=c["text"]))
          for i, (c, v) in enumerate(zip(cs, embed([c["text"] for c in cs])))]
qd.upsert("help", points)
print("stored", qd.count("help").count, "points")

q = embed(["Do you deliver to Toronto?"])[0].tolist()
t = time.perf_counter()
hits = qd.query_points("help", query=q, limit=3).points
print(f"query took {(time.perf_counter() - t) * 1000:.1f} ms")
for h in hits: print(f"  {h.score:.2f}  {h.payload['doc']} / {h.payload['section']}")
