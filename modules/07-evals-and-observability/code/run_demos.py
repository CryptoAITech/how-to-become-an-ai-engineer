"""Runs every terminal demo shown in Module 7 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). No paid LLM API key is used anywhere:
the assistant calls local_llm/server.py (a local stand-in running Qwen2.5-0.5B-Instruct on port 8800); the bigger judge
is a second copy running Qwen2.5-1.5B-Instruct on port 8801. Retrieval uses small local embedding and reranker models."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88',
           HF_HOME=str(ROOT / 'hf_home'), HF_HUB_OFFLINE='1', TIKTOKEN_CACHE_DIR=str(ROOT / 'tiktoken_cache'),
           TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1', LOCAL_LLM='http://127.0.0.1:8800',
           HF_HUB_VERBOSITY='error', PYTHONPATH=f"{ROOT/'assistant'}")
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
H = None
DEMOS = {
 's70_setup':   ('.', ['pip list | grep -E "^(openai|opentelemetry-sdk|pytest) "']),
 's71_vibe':    ('.', ['python lesson_7_1/vibe.py']),
 's72_cases':   ('evals', ['python stats.py']),
 's72_run':     ('evals', ['python run_eval.py v1', 'python run_eval.py v2']),
 's73_compare': ('evals', ['python compare.py v1 v2']),
 's73_judge':   ('evals', ['python judge_all.py', 'python calibrate.py']),
 's74_trace':   ('lesson_7_4', [('h', 'rm -f traces.jsonl'), 'python traced_run.py "How long is a password reset link valid?" "Who is the CEO of Northwind?"', 'python show_trace.py']),
 's74_monitor': ('lesson_7_4', [('h', 'rm -f traces.jsonl'), 'python traced_run.py traffic.txt', 'python monitor.py']),
 's75_gate':    ('.', ['APP_VERSION=v1 pytest -q tests/test_evals.py', 'APP_VERSION=v2 pytest -q --tb=line tests/test_evals.py', 'actionlint .github/workflows/evals.yml && echo "actionlint: no problems found"']),
 's76_report':  ('.', ['python lesson_7_6/report.py v1 v2']),
 's76_show':   ('.', ['sed -n 7,12p lesson_7_6/eval_report.md', 'sed -n 16,23p lesson_7_6/eval_report.md']),
 's7_tests':    ('.', ['python tests/test_module7.py']),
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
    p = subprocess.run(['bash', '-c', '\n'.join(script) + '\n'], capture_output=True, text=True, env=ENV, timeout=3600)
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
