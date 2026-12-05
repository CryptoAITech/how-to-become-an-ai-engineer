"""Runs every terminal demo shown in Module 6 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). No paid LLM API key is used anywhere:
model calls go to local_llm/server.py (a local stand-in running Qwen2.5-0.5B-Instruct, with tool calling);
search_help uses a small local embedding model. web_search (Wikipedia) and the crypto server (CoinGecko) call real public APIs."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88',
           HF_HOME=str(ROOT / 'hf_home'), HF_HUB_OFFLINE='1', TIKTOKEN_CACHE_DIR=str(ROOT / 'tiktoken_cache'),
           TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1', LOCAL_LLM='http://127.0.0.1:8800',
           HF_HUB_VERBOSITY='error', PYTHONPATH=f"{ROOT}:{ROOT/'lesson_6_1'}:{ROOT/'lesson_6_2'}")
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
H = None
DEMOS = {
 's60_setup':    ('.', ['pip list | grep -E "^(openai|openai-agents|langgraph|mcp) "']),
 's61_one':      ('lesson_6_1', ['python one_call.py']),
 's61_choice':   ('lesson_6_1', ['python tool_choice.py']),
 's62_run':      ('lesson_6_2', ['python run.py 1', 'python run.py 2']),
 's62_stuck':    ('lesson_6_2', ['python stuck.py']),
 's62_workflow': ('lesson_6_2', ['python workflow.py']),
 's63_graph':    ('lesson_6_3', ['python graph.py']),
 's63_sdk':      ('lesson_6_3', ['python sdk.py']),
 's64_client':   ('lesson_6_4', ['python client.py']),
 's64_agent':    ('lesson_6_4', ['python agent_mcp.py']),
 's65_guard':    ('lesson_6_5', [('h', 'rm -rf traces drafts'), 'python run.py 1', 'python run.py 2', 'python run.py 3', 'python run.py 4', 'ls traces drafts']),
 's66_research': ('lesson_6_6', [('h', 'rm -rf traces drafts notes.db'), 'python run_research.py 1', 'python run_research.py 2', 'python run_research.py 3', 'python run_research.py 4', 'python run_research.py 5', 'ls traces']),
 's66_crypto':   ('lesson_6_6', ['python crypto_client.py']),
 's6_tests':     ('.', ['python tests/test_module6.py']),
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
