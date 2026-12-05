"""PreToolUse hook: block edits to secrets and lock files (exit 2 = block)."""
import json
import sys

PROTECTED = (".env", ".pem", ".key", "secrets/", "uv.lock")

event = json.load(sys.stdin)  # Claude Code sends the tool call as JSON
path = event.get("tool_input", {}).get("file_path", "")
name = path.replace("\\", "/")
if any(p in name for p in PROTECTED) and not name.endswith(".env.example"):
    print(f"Blocked: {path} is protected. Ask the human.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
