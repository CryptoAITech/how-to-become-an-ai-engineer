"""Runs every terminal demo shown in Module 11 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). Everything is local, nothing is published:
- Keycloak 26.8.2 runs in Docker in dev mode (realm imported from northwind-chat/keycloak/);
  Postgres 17 is a private cluster (pg_local, socket /tmp, port 5434); the model is the course's local
  stand-in on 127.0.0.1:8800 (Qwen2.5-0.5B-Instruct), priced as gpt-6-luna. No paid API key is used.
- The API (uvicorn :8000) and the web app (vite preview :5173) must be running (see README.md).
- If `docker` needs sudo on your machine, the hidden wrapper in SETUP adds it; remove that wrapper if yours does not. Steps marked ('h', ...) are hidden set-up."""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
MOD = ROOT.parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
TOOLS = ROOT / '.venv/bin'          # ruff, bandit, detect-secrets (install this module's requirements)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{TOOLS}:/usr/lib/postgresql/17/bin:"
           f"{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1',
           TERM='dumb', COLUMNS='88', NO_COLOR='1', PYTHONWARNINGS='ignore', HOME=str(Path.home()),
           TEST_DATABASE_URL='postgresql://northwind@/northwind_test?host=/tmp&port=5434')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY', 'LLM_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
SETUP = ('h', 'set -a; . ./.env; set +a; docker(){ sudo docker "$@"; }')
ASK = 'curl -sN -H "Authorization: Bearer $T" --json \'{"question": "What does E-409 mean?"}\' localhost:8000/chat'
DEMOS = {
 's110_setup': ('northwind-chat', [SETUP,
     'docker ps --format "{{.Image}}  {{.Status}}"',
     'psql "$DATABASE_URL" -Atc "select version()" | cut -d" " -f1,2',
     'node --version; python -c "import fastapi; print(\'fastapi\', fastapi.__version__)"',
     'curl -s localhost:8000/health; echo; curl -s 127.0.0.1:8800/health; echo']),
 's111_auth': ('northwind-chat', [SETUP,
     'curl -s -i localhost:8000/me/usage | sed -n "1p;\\$p"; echo',
     'curl -s -H "Authorization: Bearer not.a.token" localhost:8000/me/usage; echo',
     'T=$(scripts/token.sh)   # a real token from Keycloak (the eval client)',
     'curl -s -H "Authorization: Bearer $T" localhost:8000/me/usage | jq -c "{plan, requests_used}"']),
 's111_authtests': ('northwind-chat/api', [
     'pytest tests/test_auth.py tests/test_settings.py -v | grep -oE "::test_[a-z0-9_]+ PASSED|::test_[a-z0-9_]+ FAILED"',
     'pytest -q | tail -1']),
 's111_stream': ('northwind-chat', [SETUP, ('h', 'T=$(scripts/token.sh)'),
     ASK + ' | head -n 8',
     ASK + ' | grep -A1 "^event: done" | tail -1 | cut -c7- | jq -c "{tokens_in, tokens_out, cost_usd}"']),
 's111_limits': ('northwind-chat/api', [
     'pytest tests/test_limits.py -v | grep -oE "::test_[a-z0-9_]+ PASSED|::test_[a-z0-9_]+ FAILED"']),
 's111_cost': ('northwind-chat', [SETUP,
     'psql "$DATABASE_URL" -c "SELECT username, status, tokens_in, tokens_out, cost_usd, first_token_ms '
     'FROM requests JOIN users USING (sub) WHERE username IN (\'ana\', \'ben\') ORDER BY id"']),
 's111_e2e': ('northwind-chat', [
     'node e2e/check_scroll.cjs',
     'npm --prefix web test 2>&1 | grep -E "^. (tests|pass|fail) "']),
 's111_ship': ('northwind-chat', [SETUP,
     'docker images --format "{{.Repository}}  {{.Size}}" | grep northwind-chat',
     'actionlint && echo "actionlint: no problems"',
     'bash -n deploy/cloudrun.sh && echo "cloudrun.sh: syntax ok (NOT run: no cloud account)"']),
 's112_eval': ('northwind-chat', ['python evals/run_eval.py | tail -n 14']),
 's112_check': ('northwind-chat', ['python ../lesson_11_3/check_repo.py . ../lesson_11_3/repo.json']),
 's113_site': ('lesson_11_3/portfolio', ['python make_site.py', 'ls public']),
 's113_secrets': ('northwind-chat', [
     'detect-secrets scan | jq -c .results',
     'git check-ignore -v .env',
     'git log --oneline | head -3']),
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
    p = subprocess.run(['bash', f.name], capture_output=True, text=True, env=ENV, timeout=1800)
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
