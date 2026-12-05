"""Runs every terminal demo shown in Module 8 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). No paid LLM API key and no GPU: every model
(Qwen2.5-0.5B-Instruct, Qwen2.5-1.5B-Instruct, MiniLM embeddings) runs locally on the CPU, and the LoRA
fine-tunes are trained on the CPU too."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88',
           HF_HOME=str(ROOT / 'hf_home'), HF_HUB_OFFLINE='1', PYTHONWARNINGS='ignore',
           TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1',
           HF_HUB_VERBOSITY='error', TORCH_THREADS='6')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
H = None
DEMOS = {
 's80_setup':    ('.', ['pip list | grep -E "^(peft|torch|transformers) "']),
 's81_prompting':('.', ['python lesson_8_1/prompting.py']),
 's82_params':   ('.', ['python lesson_8_2/lora_params.py']),
 's82_memory':   ('.', ['python lesson_8_2/memory.py']),
 's83_data':     ('tickets', ['python make_tickets.py', 'head -4 train.jsonl', 'python write_test.py']),
 's83_prepare':  ('.', ['python lesson_8_3/prepare.py']),
 's83_train':    ('.', ['python lesson_8_3/train.py tickets/train.jsonl adapters/router', 'du -sh adapters/router']),
 's83_predict':  ('.', ['python lesson_8_3/predict.py adapters/router']),
 's84_rag':      ('.', ['python lesson_8_4/retrieved.py', 'python lesson_8_4/bigger.py']),
 's84_seeds':    ('.', ['python lesson_8_4/seeds.py']),
 's84_compare':  ('.', ['python lesson_8_4/compare.py']),
 's84_kb':       ('.', ['python lesson_8_4/kb_finetune.py | tail -2', 'python lesson_8_4/kb_eval.py base', 'python lesson_8_4/kb_eval.py fine_tuned adapters/kb_facts']),
 's84_review':   ('.', ['python lesson_8_4/kb_review.py']),
 's84_report':   ('.', ['python lesson_8_4/report.py']),
 's8_tests':     ('.', ['python tests/test_module8.py']),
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
