# Module 5 code: Embeddings, vector databases and RAG

Every snippet shown in the Module 5 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Honest note: no paid API key, local models
The recordings used **no paid model API key**.
- **Embeddings:** `sentence-transformers/all-MiniLM-L6-v2` (Apache-2.0, 384 dimensions), run locally with sentence-transformers.
- **Reranker:** `cross-encoder/ms-marco-MiniLM-L6-v2` (Apache-2.0), run locally.
- **Answers:** the official `openai` Python SDK (Responses API) pointed at `local_llm/server.py`, the same stand-in server as Modules 3 and 4, running **Qwen2.5-0.5B-Instruct** (Apache-2.0) on the CPU with greedy decoding. The server's structured output supports enum, string and boolean fields only (no lists), which is why `cited.py` cites one source.
- **Vector stores:** a real local PostgreSQL 17 with pgvector 0.8.0, and Qdrant through `qdrant-client` in local mode (`lesson_5_3/qdrant_data/`, no server).
- **Pinecone** is described in lesson 5.3 but not demoed: the real service needs a cloud account.

The failures in the video are left in on purpose: hybrid search tying plain vectors on first place, the threshold refusing a real Toronto question, a wrong "14 days" answer the check catches, and a wrong earbuds answer it misses. Costs are estimates at gpt-6-luna list prices ($0.10 / $0.50 per 1M tokens, read 2026-12-04), not money spent. Latencies were measured on a CPU-only build box.

**To use a real provider:** in `nw.py`, replace the `client = OpenAI(base_url=..., api_key="local")` line with `client = OpenAI()`, set `OPENAI_API_KEY`, and set `MODEL` to a real model name. A hosted embedding API also works, but then re-embed every document with that same model.

## Setup
This folder can reuse Module 3's environment (share that module's `.venv`, `hf_home` and `tiktoken_cache`, or create a new venv and `pip install -r requirements.txt`). Module 5 **adds five packages**:
```bash
source .venv/bin/activate
pip install sentence-transformers==6.3.0 rank-bm25==0.2.2 qdrant-client==1.20.0 "psycopg[binary]==3.3.9" pgvector==0.5.1
HF_HOME=$PWD/hf_home python -c "from sentence_transformers import SentenceTransformer, CrossEncoder; SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2'); CrossEncoder('cross-encoder/ms-marco-MiniLM-L6-v2')"
```
Recorded with Python 3.13.5, openai 3.63.0, sentence-transformers 6.3.0, qdrant-client 1.20.0, psycopg 3.3.9, pgvector (Python) 0.5.1, rank-bm25 0.2.2, PostgreSQL 17.12, pgvector extension 0.8.0.

## Postgres with pgvector (a private local cluster)
The system packages `postgresql-17` and `postgresql-17-pgvector` were installed with apt. The demos use a private cluster in `pg_local` (next to this `code/` folder), on a Unix socket in `/tmp`, port 5433, with no TCP listener:
```bash
# one time only
/usr/lib/postgresql/17/bin/initdb -D ../pg_local
# start (and after every reboot)
/usr/lib/postgresql/17/bin/pg_ctl -D ../pg_local -o "-p 5433 -k /tmp -c listen_addresses=''" -l /tmp/m5_pg.log start
# one time only
createdb -h /tmp -p 5433 rag && psql -h /tmp -p 5433 rag -c "CREATE EXTENSION vector"
export DATABASE_URL='postgresql://YOUR_USER@/rag?host=/tmp&port=5433'     # use your own user name
# stop
/usr/lib/postgresql/17/bin/pg_ctl -D ../pg_local stop
```

## Run things
```bash
export PYTHONPATH=$PWD:$PWD/lesson_5_5:$PWD/lesson_5_6       # shared helpers (nw.py, hybrid.py, cited.py)
HF_HOME=$PWD/hf_home python local_llm/server.py &            # answers; listens on 127.0.0.1:8800
export LOCAL_LLM=http://127.0.0.1:8800
cd lesson_5_1 && HF_HOME=../hf_home python search.py
```
Run `lesson_5_3/pg_store.py` before `lesson_5_4/rag.py`: rag.py reads the table it creates. For lesson 5.7: `cd lesson_5_7 && uvicorn app:app --port 8000`, then `python measure.py` in another shell.

## Files
| Lesson | File | What it shows |
|---|---|---|
| all | `kb/*.md` | the Northwind help center: 9 pages, 35 heading sections |
| all | `nw.py` | shared helpers: `embed()`, `docs()`, `chunks()` (by heading, with a title prefix), LLM client |
| all | `questions.py` | 18 in-scope questions with a must-contain answer, 4 out-of-scope |
| 5.1 | `lesson_5_1/embed.py` | three sentences, 384 numbers each, cosine similarity (0.62 vs −0.05) |
| 5.1 | `lesson_5_1/search.py` | a tiny semantic search with no shared words |
| 5.2 | `lesson_5_2/chunkers.py` | fixed-size chunks with overlap (20, 60, 250 tokens) and by heading |
| 5.2 | `lesson_5_2/compare.py` | chunk counts and sizes (81 / 38 / 9 / 35) |
| 5.2 | `lesson_5_2/hit_rate.py` | hit@1 and hit@3 per strategy on the test set |
| 5.3 | `lesson_5_3/pg_store.py` | pgvector table, HNSW index (cosine), search in plain SQL |
| 5.3 | `lesson_5_3/qdrant_store.py` | the same with a Qdrant collection (local mode) |
| 5.4 | `lesson_5_4/rag.py` | retrieve from Postgres, augment the prompt, generate |
| 5.5 | `lesson_5_5/hybrid.py` | BM25 + vectors, reciprocal rank fusion (c = 60) |
| 5.5 | `lesson_5_5/examples.py` | error-code and tablet questions: keyword vs vector vs hybrid |
| 5.5 | `lesson_5_5/rerank.py` | cross-encoder reranking of the top 10 |
| 5.5 | `lesson_5_5/evaluate.py` | four methods, one test set: hit@1, hit@3, time per query |
| 5.6 | `lesson_5_6/cited.py` | citation as a `Literal[1, 2, 3]` field, refusal below a score, a cheap check |
| 5.7 | `lesson_5_7/app.py` | FastAPI `POST /ask` with latency, tokens and cost |
| 5.7 | `lesson_5_7/measure.py` | hit rate, answered, check ok, refusals, p50/p95, cost |

## Tests
```bash
PYTHONPATH=$PWD:$PWD/lesson_5_5:$PWD/lesson_5_6 HF_HOME=$PWD/hf_home python tests/test_module5.py   # 9 checks; no server, database or key needed
python run_demos.py               # re-runs every demo and rewrites _outputs/ (needs the local server and Postgres)
```
Warning: the narration quotes the recorded outputs (scores, latencies, answers). With greedy decoding they should repeat on the same setup, but latencies and, on another machine or library version, scores can differ.
