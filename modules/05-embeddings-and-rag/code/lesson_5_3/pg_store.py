import os, time
import psycopg
from pgvector.psycopg import register_vector
from nw import chunks, embed

db = psycopg.connect(os.environ["DATABASE_URL"], autocommit=True)
db.execute("CREATE EXTENSION IF NOT EXISTS vector")
register_vector(db)
db.execute("DROP TABLE IF EXISTS chunks")
db.execute("CREATE TABLE chunks (id serial PRIMARY KEY, doc text, section text, body text, embedding vector(384))")

cs = chunks()
for c, v in zip(cs, embed([c["text"] for c in cs])):
    db.execute("INSERT INTO chunks (doc, section, body, embedding) VALUES (%s, %s, %s, %s)", (c["doc"], c["section"], c["text"], v))
db.execute("CREATE INDEX ON chunks USING hnsw (embedding vector_cosine_ops)")
print("stored", db.execute("SELECT count(*) FROM chunks").fetchone()[0], "chunks")

q = embed(["Do you deliver to Toronto?"])[0]
t = time.perf_counter()
rows = db.execute("SELECT doc, section, 1 - (embedding <=> %s) AS score FROM chunks ORDER BY embedding <=> %s LIMIT 3", (q, q)).fetchall()
print(f"query took {(time.perf_counter() - t) * 1000:.1f} ms")
for doc, section, score in rows: print(f"  {score:.2f}  {doc} / {section}")
