import os
import psycopg
from pgvector.psycopg import register_vector
from nw import client, embed, MODEL

db = psycopg.connect(os.environ["DATABASE_URL"]); register_vector(db)    # the table from lesson 5.3

def retrieve(question, k=3):
    q = embed([question])[0]
    return db.execute("SELECT doc, section, body FROM chunks ORDER BY embedding <=> %s LIMIT %s", (q, k)).fetchall()

def answer(question):
    hits = retrieve(question)                                                         # 1. retrieve
    context = "\n\n".join(f"<doc>\n{body}\n</doc>" for _, _, body in hits)            # 2. augment
    r = client.responses.create(model=MODEL, max_output_tokens=80,                    # 3. generate
                                instructions="Answer in one or two sentences using only the documents.",
                                input=f"<documents>\n{context}\n</documents>\n\nQuestion: {question}")
    return r.output_text, hits, r.usage.input_tokens

if __name__ == "__main__":
    for q in ["How long is a password reset link valid?", "How much does CarePlus cost for a laptop?", "Do you deliver to Toronto?"]:
        text, hits, n = answer(q)
        print(f"Q: {q}\n   sources: {', '.join(f'{d}/{s}' for d, s, _ in hits)}\n   A: {text}  ({n} tokens in)")
