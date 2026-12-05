"""Runs every terminal demo shown in Module 4 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). No paid LLM API key is used anywhere:
API demos talk to local_llm/server.py (a local stand-in running Qwen2.5-0.5B-Instruct)."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88',
           HF_HOME=str(ROOT / 'hf_home'), HF_HUB_OFFLINE='1', TIKTOKEN_CACHE_DIR=str(ROOT / 'tiktoken_cache'),
           TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1', LOCAL_LLM='http://127.0.0.1:8800')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
H = None
DEMOS = {
 's40_setup':   ('lesson_4_0', ['echo $LOCAL_LLM', 'pip list | grep -E "^(openai|pydantic|tiktoken) "']),
 's41_compare': ('lesson_4_1', ['python compare.py']),
 's41_labels':  ('lesson_4_1', ['python labels.py']),
 's42_budget':  ('lesson_4_2', ['python budget.py']),
 's42_ground':  ('lesson_4_2', ['python grounding.py']),
 's43_window':  ('lesson_4_3', ['python window.py']),
 's43_summary': ('lesson_4_3', ['python summary.py']),
 's43_long':    ('lesson_4_3', ['python long_term.py']),
 's44_inject':  ('lesson_4_4', ['python inject.py']),
 's44_check':   ('lesson_4_4', ['python check_output.py']),
 's44_guard':   ('lesson_4_4', ['python guard.py']),
 's4_tests':    ('.', ['python tests/test_module4.py']),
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
