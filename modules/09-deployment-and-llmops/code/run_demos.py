"""Runs every terminal demo shown in Module 9 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over), inside `sg docker` so the docker CLI works without sudo.
No paid LLM API key is used anywhere: model calls go to local_llm/server.py (the course's local stand-in running
Qwen2.5-0.5B-Instruct on port 8800, and Qwen2.5-1.5B-Instruct on 8801) or to a local Ollama server (port 11434).
Nothing is deployed to a cloud. Steps marked ('h', ...) are hidden set-up/tear-down and are not shown on screen."""
import json, os, subprocess, re, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}",
           PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88', NO_COLOR='1', HF_HOME=str(ROOT / 'hf_home'),
           HF_HUB_OFFLINE='1', TRANSFORMERS_VERBOSITY='error', HF_HUB_DISABLE_PROGRESS_BARS='1', TQDM_DISABLE='1',
           OLLAMA_HOST='127.0.0.1:11434', PYTHONWARNINGS='ignore')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY', 'LLM_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
UP = ('h', 'until curl -s 127.0.0.1:8080/health >/dev/null; do sleep 1; done')
def app(env='', log='/dev/null'):
    return ('h', f'{env} nohup uvicorn main:app --app-dir app --port 8080 --no-access-log > {log} 2>/tmp/m9_demo_app.err & '
                 f'echo $! > /tmp/m9_demo_app.pid')
DOWN = ('h', 'kill $(cat /tmp/m9_demo_app.pid); sleep 1')
ASK = './ask.sh "%s"'
DEMOS = {
 's90_setup':  ('.', ['docker --version', 'docker compose version', 'pip list | grep -E "^(fastapi|uvicorn|prometheus.client) "']),
 's91_build':  ('.', ['docker build -q -t northwind-api . && docker build -q -t northwind-llm local_llm',
                      'docker images --format "{{.Repository}}  {{.Size}}" | grep northwind']),
 's91_up':     ('.', [('h', 'export COMPOSE_FILE=compose.yaml:compose.box.yaml'),   # box-only override, see compose.box.yaml
                      'docker compose up -d --wait 2>/dev/null', 'docker compose ps --format "{{.Service}}  {{.Status}}"',
                      'curl -s localhost:8080/health; echo', ASK % 'How long is a password reset link valid?',
                      'docker compose logs api | grep request_id | tail -1 | cut -c1-96', ('h', 'docker compose down >/dev/null 2>&1')]),
 's92_prod':   ('.', ['docker run --rm -e APP_ENV=prod northwind-api 2>&1 | tail -1', 'cat lesson_9_2/fake-prod.env',
                      'docker run -d --rm --name nw-prod --env-file lesson_9_2/fake-prod.env -p 9090:9090 northwind-api | cut -c1-12',
                      'sleep 25; docker ps --format "{{.Names}}  {{.Status}}"; curl -s localhost:9090/health; echo',
                      ('h', 'docker stop nw-prod >/dev/null 2>&1')]),
 's93_settings': ('.', ['python lesson_9_3/show_settings.py', 'APP_ENV=prod python lesson_9_3/show_settings.py',
                        'APP_ENV=prod LLM_API_KEY=sk-test-not-real python lesson_9_3/show_settings.py | head -3']),
 's93_ci':     ('.', ['actionlint .github/workflows/deploy.yml && echo "actionlint: no problems found"',
                      'python tests/test_module9.py']),
 's94_cache':  ('.', ['python lesson_9_4/cache_demo.py']),
 's94_burst':  ('.', [app('RATE_PER_MIN=5'), UP, 'python lesson_9_4/burst.py', DOWN]),
 's94_route':  ('.', ['python lesson_9_4/route_table.py']),
 's95_load':   ('.', [('h', 'PORT=8802 nohup python local_llm/server.py >/tmp/m9_demo_llm.log 2>&1 & echo $! > /tmp/m9_demo_llm.pid; '
                       'until curl -s 127.0.0.1:8802/health >/dev/null; do sleep 1; done; rm -f lesson_9_5/requests.log'),
                      app('LLM_BASE_URL=http://127.0.0.1:8802/v1', 'lesson_9_5/requests.log'), UP,
                      ('h', '(sleep 45; kill $(cat /tmp/m9_demo_llm.pid)) &'),
                      'python lesson_9_5/load_test.py',
                      'curl -s localhost:8080/metrics | grep -E "^app_(requests_total|cost_usd_total|cache_total)"', DOWN]),
 's95_monitor': ('.', ['tail -1 lesson_9_5/requests.log | cut -c1-90', 'python lesson_9_5/monitor.py lesson_9_5/requests.log']),
 's96_ollama': ('.', ['ollama create qwen2.5-0.5b -f lesson_9_6/Modelfile 2>&1 | tail -1', 'ollama list',
                      'ollama run qwen2.5-0.5b "In one sentence: what is a container?" 2>/dev/null | fold -sw 80']),
 's96_app':    ('.', [app('LLM_BASE_URL=http://127.0.0.1:11434/v1 LLM_API=chat MODEL_SMALL=qwen2.5-0.5b'), UP,
                      ASK % 'Which payment methods do you accept?', ASK % 'What does E-409 mean?', DOWN]),
 's96_eval':   ('.', ['python lesson_9_6/ollama_eval.py']),
 's9_tests':   ('.', ['python tests/test_module9.py']),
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
    p = subprocess.run(['sg', 'docker', '-c', f'bash {f.name}'], capture_output=True, text=True, env=ENV, timeout=5400)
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
