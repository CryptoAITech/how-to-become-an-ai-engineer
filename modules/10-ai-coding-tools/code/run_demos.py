"""Runs every terminal demo shown in Module 10 and records the REAL output to _outputs/<id>.json.
Each demo runs in one bash session (cd/env carry over). Everything is local:
- Claude Code and Codex CLIs are installed from npm only to show --version/--help (no login, no account,
  no prompts sent). The hooks are tested by feeding them the documented JSON on stdin, NOT inside Claude Code.
- "AI-written code" comes from a small local model (Qwen2.5-Coder-1.5B-Instruct, 4-bit GGUF) served by Ollama
  on 127.0.0.1:11434. No paid API key is used anywhere.
Steps marked ('h', ...) are hidden set-up/tear-down and are not shown on screen."""
import json, os, subprocess, re, sys, tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parent
MOD = ROOT.parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}",
           HOME=str(ROOT / '_home'), PYTHONDONTWRITEBYTECODE='1', TERM='dumb', COLUMNS='88', NO_COLOR='1',
           OLLAMA_HOST='127.0.0.1:11434', PYTHONWARNINGS='ignore', DISABLE_AUTOUPDATER='1')
for k in ('XAI_API_KEY', 'OPENAI_API_KEY', 'ANTHROPIC_API_KEY', 'GEMINI_API_KEY', 'GOOGLE_API_KEY', 'LLM_API_KEY'):
    ENV.pop(k, None)   # demos never see any real key
RESET = ('h', 'git switch -q main 2>/dev/null; git reset -q --hard start; '
              'git branch -D ai/search ai/sort review/search-and-sort >/dev/null 2>&1; '
              'rm -f tests/test_search.py tests/test_list.py')
SPEC = '../lesson_10_3/spec'
DEMOS = {
 's100_setup': ('chatlog', ['claude --version; codex --version',
                            'ruff --version; bandit --version | head -1; pytest --version',
                            'pytest -q | tail -1']),
 's101_files': ('chatlog', ['git ls-files | grep -E "^(AGENTS|CLAUDE)|^\\.claude|^\\.cursor|^plans"',
                            'wc -l AGENTS.md CLAUDE.md']),
 's101_plan':  ('chatlog', ['claude --help | tr -s " \\n" " " | grep -o "permission-mode <mode>[^)]*)" | fold -sw 80']),
 's101_hooks': ('chatlog', ['T=.claude/hooks/tests; jq -c .tool_input $T/edit_env.json',
                            'python3 .claude/hooks/protect.py < $T/edit_env.json; echo "exit $?"',
                            'python3 .claude/hooks/protect.py < $T/edit_store.json; echo "exit $?"',
                            'bash .claude/hooks/lint.sh < $T/wrote_bad.json 2>&1 | cut -c1-88; echo "exit ${PIPESTATUS[0]}"']),
 's102_codex': ('chatlog', ['codex --help | grep -A3 -- "-s, --sandbox" | grep -v "^ *$"',
                            'codex --help | grep -E "^  (exec|review|cloud) "']),
 's103_gen':   ('chatlog', ['ollama list | cut -c1-48',
                            'python3 ../lesson_10_3/generate.py search',
                            'python3 ../lesson_10_3/generate.py sort']),
 's103_search': ('chatlog', [RESET, ('h', f'git switch -q -c ai/search && cp ../lesson_10_3/ai_store_search.py chatlog/store.py '
                                       f'&& cp {SPEC}/test_search.py tests/'),
                             'git diff --stat | head -1',
                             'pytest -q tests/test_search.py 2>&1 | tail -2 | cut -c1-88',
                             'PYTHONPATH=. python3 ../lesson_10_3/try_percent.py',
                             'ruff check -q . && bandit -q -r chatlog && echo "ruff + bandit: no issues"', RESET]),
 's103_sort':  ('chatlog', [RESET, ('h', f'git switch -q -c ai/sort && cp ../lesson_10_3/ai_store_sort.py chatlog/store.py '
                                     f'&& cp {SPEC}/test_list.py tests/'),
                            'git diff chatlog/store.py | grep -E "^\\+ +(f\\"|if|raise)" | cut -c1-88',
                            'pytest -q tests/test_list.py 2>&1 | tail -2 | cut -c1-88',
                            'ruff check --output-format concise . | head -1 | cut -c1-88',
                            'bandit -q -r chatlog -f custom --msg-template "{relpath}:{line} {test_id} {severity}"',
                            RESET]),
 's103_fixed': ('chatlog', [RESET, ('h', f'git switch -q -c review/search-and-sort && cp ../lesson_10_3/fixed_store.py '
                                      f'chatlog/store.py && cp {SPEC}/test_*.py tests/'),
                            'pytest -q | tail -1',
                            'ruff check . && bandit -q -r chatlog && echo "bandit: no issues"',
                            'detect-secrets scan chatlog tests | jq -c .results',
                            'detect-secrets scan .env | jq -c ".results[][] | {type, line_number}"',
                            'git check-ignore -v .env',
                            ('h', 'git add -A && git commit -qm "search_messages + list_messages (reviewed)"; git switch -q main')]),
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
