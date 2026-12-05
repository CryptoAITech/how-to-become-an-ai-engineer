"""Runs every terminal demo shown in Module 12 and records the REAL output to _outputs/<id>.json.
Everything is local and offline: plain Python scripts over cited data files (see docs/SOURCES.md).
The job posting and resumes in lesson_12_3 are samples written for this course. No server, no network, no API key."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1',
           TERM='dumb', COLUMNS='88', NO_COLOR='1', PYTHONWARNINGS='ignore', HOME=str(Path.home()))
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY', 'LLM_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
DEMOS = {
 's122_spread': ('lesson_12_2', ['python salary.py']),
 's122_offer': ('lesson_12_2', ['python salary.py --offer 150000 --stock 20000 --bonus 10000']),
 's123_match': ('lesson_12_3', ['python match.py sample_posting.md sample_resume.md']),
 's123_fix': ('lesson_12_3', ['python match.py --bullets sample_resume.md',
                              'python match.py sample_posting.md sample_resume_v2.md | grep -E "missing|resume$"',
                              'python match.py --bullets sample_resume_v2.md']),
 's124_why': ('lesson_12_4', ['python kit.py why-rag']),
 's124_eval': ('lesson_12_4', ['python kit.py evaluate']),
 's124_design': ('lesson_12_4', ['python kit.py design']),
 's124_tests': ('.', ['pytest -q tests | tail -1']),
}
def clean(s):
    s = s.replace(str(ROOT) + '/', '').replace(str(ROOT), '.')
    s = re.sub(r'\x1b\[[0-9;?]*[A-Za-z]', '', s)
    return s.rstrip('\n')
def run(did):
    cwd, cmds = DEMOS[did]; script = ['set +e', f'cd {ROOT/cwd}']
    for i, c in enumerate(cmds):
        hidden = isinstance(c, tuple); cmd = c[1] if hidden else c
        script.append(f'echo "@@{i}@@"')
        script.append(cmd if hidden else '{ ' + cmd + '\n} 2>&1')
    with tempfile.NamedTemporaryFile('w', suffix='.sh', delete=False) as f: f.write('\n'.join(script) + '\n')
    p = subprocess.run(['bash', f.name], capture_output=True, text=True, env=ENV, timeout=600)
    os.unlink(f.name)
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
