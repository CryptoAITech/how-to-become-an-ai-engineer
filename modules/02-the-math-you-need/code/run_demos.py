"""Runs every terminal demo shown in Module 2 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over)."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88')
ENV.pop('XAI_API_KEY', None)   # demos never see any real key
H = None
DEMOS = {
 's20_setup': ('lesson_2_0', [(H, 'rm -rf math-demos && mkdir math-demos && cd math-demos && python3 -m venv .venv'),
               'source .venv/bin/activate', 'pip install -q numpy',
               'python -c "import numpy as np; print(np.__version__)"',
               'python -c "import numpy as np; print(np.array([1, 2, 3]) * 2)"', (H, 'cd .. && rm -rf math-demos')]),
 's21_vec':    ('lesson_2_1', ['python vectors.py']),
 's21_len':    ('lesson_2_1', ['python length.py']),
 's21_search': ('lesson_2_1', ['python search.py']),
 's22_soft':   ('lesson_2_2', ['python softmax.py']),
 's22_temp':   ('lesson_2_2', ['python temperature.py']),
 's22_samp':   ('lesson_2_2', ['python sampling.py']),
 's22_topp':   ('lesson_2_2', ['python top_p.py']),
 's23_lat':    ('lesson_2_3', ['python latency.py']),
 's23_margin': ('lesson_2_3', ['python margin.py']),
 's23_ab':     ('lesson_2_3', ['python ab_test.py']),
 's2_tests':   ('.', ['python tests/test_module2.py']),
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
    p = subprocess.run(['bash', '-c', '\n'.join(script) + '\n'], capture_output=True, text=True, env=ENV, timeout=300)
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
