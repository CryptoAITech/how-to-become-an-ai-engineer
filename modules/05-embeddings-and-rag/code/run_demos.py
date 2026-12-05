"""Runs every terminal demo shown in Module 5 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). No paid LLM API key is used anywhere:
LLM demos talk to local_llm/server.py (a local stand-in running Qwen2.5-0.5B-Instruct);
embeddings and reranking use small local sentence-transformers models; vectors live in a local Postgres + pgvector."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88',
           HF_HOME=str(ROOT / 'hf_home'), HF_HUB_OFFLINE='1', TIKTOKEN_CACHE_DIR=str(ROOT / 'tiktoken_cache'),
           TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1', LOCAL_LLM='http://127.0.0.1:8800',
           HF_HUB_VERBOSITY='error', PYTHONPATH=f"{ROOT}:{ROOT/'lesson_5_5'}:{ROOT/'lesson_5_6'}",
           DATABASE_URL='postgresql://box@/rag?host=/tmp&port=5433')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
H = None
DEMOS = {
 's50_setup':    ('lesson_5_0', ['pip list | grep -E "^(sentence-transformers|rank-bm25|qdrant-client|psycopg|pgvector) "',
                                 'psql "$DATABASE_URL" -tAc "SELECT \'pgvector \' || extversion FROM pg_extension WHERE extname = \'vector\'"']),
 's51_embed':    ('lesson_5_1', ['python embed.py']),
 's51_search':   ('lesson_5_1', ['python search.py']),
 's52_compare':  ('lesson_5_2', ['python compare.py']),
 's52_hit':      ('lesson_5_2', ['python hit_rate.py']),
 's53_pg':       ('lesson_5_3', ['python pg_store.py']),
 's53_qdrant':   ('lesson_5_3', ['python qdrant_store.py']),
 's54_rag':      ('lesson_5_4', ['python rag.py']),
 's55_examples': ('lesson_5_5', ['python examples.py']),
 's55_eval':     ('lesson_5_5', ['python evaluate.py']),
 's56_cited':    ('lesson_5_6', ['python cited.py']),
 's57_app':      ('lesson_5_7', ['uvicorn app:app --port 8000 > app.log 2>&1 &',
                                 ('h', 'for i in $(seq 90); do curl -s localhost:8000/health >/dev/null && break; sleep 1; done'),
                                 'curl -s localhost:8000/ask -H "Content-Type: application/json" -d \'{"question": "What does E-409 mean?"}\' | python -m json.tool',
                                 'python measure.py',
                                 ('h', 'pkill -f "uvicorn app:ap[p] --port 8000"; true')]),
 's5_tests':     ('.', ['python tests/test_module5.py']),
}
def clean(s):
    s = s.replace(str(ROOT) + '/', '').replace(str(ROOT), '.')
    s = re.sub(r'\x1b\[[0-9;]*m', '', s)
    return s.rstrip('\n')
def run(did):
    cwd, cmds = DEMOS[did]; (ROOT / cwd).mkdir(exist_ok=True); script = ['set +e', f'cd {ROOT/cwd}']
    for i, c in enumerate(cmds):
        hidden = isinstance(c, tuple); cmd = c[1] if hidden else c
        script.append(f'echo "@@{i}@@"')
        script.append(cmd if hidden else '{ ' + cmd + '\n} 2>&1')
    p = subprocess.run(['bash', '-c', '\n'.join(script) + '\n'], capture_output=True, text=True, env=ENV, timeout=600)
    parts = re.split(r'@@(\d+)@@\n?', p.stdout)
    outs = {int(parts[k]): parts[k + 1] for k in range(1, len(parts), 2)}
    if p.stderr.strip(): print(did, 'STDERR:', p.stderr[-400:])
    res = [dict(cmd=c, out=clean(outs.get(i, ''))) for i, c in enumerate(cmds) if not isinstance(c, tuple)]
    json.dump(res, open(OUT / f'{did}.json', 'w'), indent=1)
    return res
if __name__ == '__main__':
    for d in sys.argv[1:] or list(DEMOS):
        for r in run(d): print(f'$ {r["cmd"]}\n{r["out"]}')
        print('-' * 60)
