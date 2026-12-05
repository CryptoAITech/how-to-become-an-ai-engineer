"""Tests for the Claude Code hook scripts, fed the documented stdin JSON (run from code/)."""
import json, subprocess, sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1] / "chatlog"


def run(script, event):
    cmd = [sys.executable, script] if script.endswith(".py") else ["bash", script]
    return subprocess.run(cmd, input=json.dumps(event), text=True, capture_output=True, cwd=REPO)


def edit(path, event="PreToolUse"):
    return {"hook_event_name": event, "tool_name": "Edit", "tool_input": {"file_path": path}}


def test_protect_blocks_env_and_keys():
    for p in [".env", ".env.prod", "certs/server.pem", "secrets/token.txt"]:
        r = run(".claude/hooks/protect.py", edit(p))
        assert r.returncode == 2 and "protected" in r.stderr


def test_protect_allows_code_and_example():
    for p in ["chatlog/store.py", ".env.example", "README.md"]:
        assert run(".claude/hooks/protect.py", edit(p)).returncode == 0


def test_lint_hook_flags_bad_file_and_skips_non_python():
    r = run(".claude/hooks/lint.sh", edit(".claude/hooks/tests/bad_example.py", "PostToolUse"))
    assert r.returncode == 2 and "S608" in r.stderr
    assert run(".claude/hooks/lint.sh", edit("README.md", "PostToolUse")).returncode == 0
