"""Runs every terminal demo shown in Module 3 and records the REAL output to _outputs/<id>.json.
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
CURL = 'curl -s $LOCAL_LLM/v1/messages -H "content-type: application/json" -d @hello.json | python -m json.tool'
DEMOS = {
 's30_setup': ('lesson_3_0', [(H, 'rm -rf llm-demos && mkdir llm-demos && cd llm-demos && python3 -m venv .venv'),
               'source .venv/bin/activate', 'pip install -q openai anthropic google-genai tiktoken pydantic',
               'pip list | grep -E "^(openai|anthropic|google-genai|tiktoken|pydantic) "', (H, 'cd .. && rm -rf llm-demos')]),
 's31_tokens': ('lesson_3_1', ['python tokens.py']),
 's31_ratio':  ('lesson_3_1', ['python ratio.py']),
 's31_next':   ('lesson_3_1', ['python next_token.py']),
 's31_gen':    ('lesson_3_1', ['python generate.py']),
 's31_facts':  ('lesson_3_1', ['python model_facts.py']),
 's32_prices': ('lesson_3_2', ['python prices.py']),
 's32_speed':  ('lesson_3_2', ['python speed.py']),
 's33_curl':   ('lesson_3_3', ['export LOCAL_LLM=http://127.0.0.1:8800', 'cat hello.json', CURL]),
 's33_openai': ('lesson_3_3', ['python openai_call.py']),
 's33_anth':   ('lesson_3_3', ['python anthropic_call.py']),
 's33_gem':    ('lesson_3_3', ['python gemini_call.py']),
 's33_hist':   ('lesson_3_3', ['python chat_history.py']),
 's33_stream': ('lesson_3_3', ['python stream.py']),
 's34_schema': ('lesson_3_4', ['python ticket.py']),
 's34_valid':  ('lesson_3_4', ['python validate.py']),
 's34_batch':  ('lesson_3_4', ['python batch.py']),
 's34_struct': ('lesson_3_4', ['python structured.py']),
 's34_chat':   ('lesson_3_4', ['printf "What does API stand for?\\nGive me one tip for writing a good prompt.\\n" | python chatbot.py']),
 's35_cost':   ('lesson_3_5', ['python cost.py']),
 's35_levers': ('lesson_3_5', ['python levers.py']),
 's3_tests':   ('.', ['python tests/test_module3.py']),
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
