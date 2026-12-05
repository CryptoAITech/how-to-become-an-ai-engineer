"""Runs every terminal demo shown in Module 1 and records the REAL output to _outputs/<id>.json.
Each command runs in one persistent bash session per demo (so cd/env carry over)."""
import json, os, subprocess, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
OUT = ROOT / '_outputs'; OUT.mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=f"{ROOT/'.venv/bin'}:{os.environ['PATH']}", PYTHONDONTWRITEBYTECODE='1',
           GIT_AUTHOR_NAME='Student', GIT_AUTHOR_EMAIL='student@example.com',
           GIT_COMMITTER_NAME='Student', GIT_COMMITTER_EMAIL='student@example.com',
           GIT_AUTHOR_DATE='2026-12-04T09:00:00', GIT_COMMITTER_DATE='2026-12-04T09:00:00', TERM='dumb', COLUMNS='88')
ENV.pop('XAI_API_KEY', None)   # demos never see any real key
H = None  # hidden setup command marker
CLI_V1 = '''def main() -> None:
    print("ai-notes is ready")


if __name__ == "__main__":
    main()
'''
CLI_V2 = '''import sys


def word_count(text: str) -> int:
    return len(text.split())


def main() -> None:
    print(word_count(" ".join(sys.argv[1:])))


if __name__ == "__main__":
    main()
'''
TEST_V2 = '''from ai_notes.cli import word_count


def test_word_count():
    assert word_count("ship small things") == 3
'''
def w(path, text):  # hidden helper: write a file via heredoc
    return f"mkdir -p $(dirname {path}) && cat > {path} <<'PYEOF'\n{text}PYEOF"
DEMOS = {
 's10_setup':  ('lesson_1_0', [(H, 'rm -rf my-project && mkdir my-project && cd my-project'), 'python3 --version',
                 'python3 -m venv .venv', 'source .venv/bin/activate', 'which python', 'pip install -q pydantic',
                 'pip list | grep -i pydantic']),
 's11_basics': ('lesson_1_1', ['python basics.py']),
 's11_str':    ('lesson_1_1', ['python strings.py']),
 's11_ctl':    ('lesson_1_1', ['python control.py']),
 's11_err':    ('lesson_1_1', ['python safe_parse.py']),
 's11_func':   ('lesson_1_1', ['python functions.py']),
 's11_cls':    ('lesson_1_1', ['python classes.py']),
 's11_pyd':    ('lesson_1_1', ['python models.py']),
 's12_files':  ('lesson_1_2', [(H, 'rm -rf data'), 'python files.py', 'cat data/record.json']),
 's12_env':    ('lesson_1_2', [(H, 'rm -f .env'), 'python env_demo.py', 'cp .env.example .env',
                               'echo "MY_API_KEY=demo-not-a-real-key-123" > .env', 'python env_demo.py', 'cat .gitignore']),
 's12_csv':   ('lesson_1_2', [(H, 'mkdir -p data'), 'python csv_demo.py', 'cat data/questions.csv']),
 's12_jsonl': ('lesson_1_2', [(H, 'mkdir -p data'), 'python jsonl_demo.py', 'cat data/chats.jsonl']),
 's12_shell': ('lesson_1_2', ['export APP_MODE=dev', 'echo $APP_MODE', 'python -c "import os; print(os.environ.get(\'APP_MODE\'))"',
                              'python -c "import os; print(os.environ.get(\'NOT_SET\', \'fallback\'))"']),
 's12_git':   ('lesson_1_2', [(H, 'rm -rf .git && echo "MY_API_KEY=demo-not-a-real-key-123" > .env'), 'git init -q', 'git status --short',
                              'git check-ignore -v .env', (H, 'rm -rf .git')]),
 's13_curl':  ('lesson_1_3', ['curl -sI https://api.github.com/repos/fastapi/fastapi | grep -iE "^(HTTP|content-type|x-ratelimit-limit|x-ratelimit-remaining)"']),
 's13_get':    ('lesson_1_3', ['python get_repo.py']),
 's13_search': ('lesson_1_3', ['python search.py']),
 's13_post':   ('lesson_1_3', ['python post_json.py']),
 's13_err':    ('lesson_1_3', ['python errors.py']),
 's14_tree':   ('lesson_1_4', [(H, 'rm -rf ai-notes remote && mkdir ai-notes && cd ai-notes'),
                 (H, w('README.md', '# ai-notes\n\nA tiny note-taking CLI for AI experiments.\n')),
                 (H, w('src/ai_notes/__init__.py', '')), (H, w('src/ai_notes/cli.py', CLI_V1)),
                 (H, w('tests/test_cli.py', 'def test_placeholder():\n    assert True\n')),
                 (H, w('requirements.txt', 'pytest\n')), (H, w('.gitignore', '.env\n.venv/\n__pycache__/\n')),
                 (H, w('.env.example', 'MY_API_KEY=your-key-here\n')), (H, w('.env', 'MY_API_KEY=demo-not-a-real-key-123\n')),
                 (H, w('pyproject.toml', '[tool.pytest.ini_options]\npythonpath = ["src"]\n')),
                 'find . -type f | sort']),
 's14_git1':   ('lesson_1_4/ai-notes', ['git init -b main', 'git status --short', 'git add .', 'git check-ignore -v .env',
                 'git commit -m "Project skeleton"', 'git log --oneline']),
 's14_branch': ('lesson_1_4/ai-notes', ['git switch -c add-word-count', (H, w('src/ai_notes/cli.py', CLI_V2)),
                 (H, w('tests/test_cli.py', TEST_V2)), 'git status --short', 'git diff --stat', 'python -m pytest -q',
                 'git commit -am "Add word count"', 'git switch main', 'git merge add-word-count', 'git log --oneline']),
 's14_push':   ('lesson_1_4/ai-notes', [(H, 'git init -q --bare ../remote/ai-notes.git'),
                 'git remote add origin ../remote/ai-notes.git', 'git push -u origin main', 'git status -sb']),
 's14_cli':   ('lesson_1_4/ai-notes', ['PYTHONPATH=src python -m ai_notes.cli ship small things fast']),
 's15_run':    ('lesson_1_5', [(H, './server.sh start'),
                 'uvicorn app.main:app --port 8000   # (running in another terminal)',
                 'curl -s localhost:8000/health',
                 """curl -s --json '{"text": "ship small APIs"}' localhost:8000/notes""",
                 'curl -s localhost:8000/notes/1',
                 'curl -s localhost:8000/notes/42',
                 """curl -s -o /dev/null -w "%{http_code}\\n" --json '{"text": ""}' localhost:8000/notes""",
                 'python show_docs.py',
                 (H, './server.sh stop')]),
 's15_test':   ('lesson_1_5', ['python -m pytest -q']),
 's16_sql':    ('lesson_1_6', [(H, 'rm -f notes.db'), 'python sql.py 01_tables.sql', 'python sql.py 02_select.sql',
                 'python sql.py 03_join.sql', 'python sql.py 04_group.sql']),
 's16_change': ('lesson_1_6', ['python sql.py 05_change.sql', 'python safe_query.py']),
}
def clean(s):
    s = s.replace(str(ROOT) + '/', '').replace(str(ROOT), '.')
    s = re.sub(r'\x1b\[[0-9;]*m', '', s)
    return s.rstrip('\n')
def run(did):
    cwd, cmds = DEMOS[did]; script = ['set +e', f'cd {ROOT/cwd}']
    for i, c in enumerate(cmds):
        hidden = isinstance(c, tuple); cmd = c[1] if hidden else c
        script.append(f'echo "@@{i}@@"')
        script.append(cmd if hidden else '{ ' + cmd.split('   #')[0] + '\n} 2>&1')
        if not hidden and 'uvicorn app.main' in cmd: script[-1] = 'cat /tmp/uv8000.log'
    p = subprocess.run(['bash', '-c', '\n'.join(script) + '\n'], capture_output=True, text=True, env=ENV, timeout=180)
    allout = p.stdout + p.stderr if not p.stdout.endswith('\n') else p.stdout
    parts = re.split(r'@@(\d+)@@\n?', p.stdout)
    outs = {int(parts[k]): parts[k + 1] for k in range(1, len(parts), 2)}
    if p.stderr.strip(): print(did, 'STDERR (not captured per-cmd):', p.stderr[-400:])
    res = []
    for i, c in enumerate(cmds):
        if isinstance(c, tuple): continue
        res.append(dict(cmd=c, out=clean(outs.get(i, ''))))
    json.dump(res, open(OUT / f'{did}.json', 'w'), indent=1)
    return res
if __name__ == '__main__':
    ids = sys.argv[1:] or list(DEMOS)
    for d in ids:
        for r in run(d): print(f'$ {r["cmd"]}\n{r["out"]}')
        print('-' * 60)
