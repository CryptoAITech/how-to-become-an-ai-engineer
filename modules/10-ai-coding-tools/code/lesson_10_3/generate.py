"""Ask a small local coding model (via Ollama) to add a feature to chatlog/store.py.

This is the "AI-written code" we review in lesson 10.3. Runs fully on the box.
"""
import json
import pathlib
import re
import sys
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
STORE = ROOT / "chatlog" / "chatlog" / "store.py"
TASKS = {
    "search": "Add a function search_messages(conn, user, keyword) to this file. It returns a "
              "list of (role, text) tuples for that user's messages whose text contains the "
              "keyword.",
    "sort": "Add a function list_messages(conn, user, sort_by) to this file, so callers can "
            "sort a user's messages by any column name they pass in.",
}
ASK = " Reply with the complete updated file in one python code block."
name = sys.argv[1] if len(sys.argv) > 1 else "search"
TASK = TASKS[name] + ASK

prompt = f"{TASK}\n\n```python\n{STORE.read_text()}```"
body = json.dumps({"model": "qwen-coder-local", "prompt": prompt, "stream": False,
                   "options": {"temperature": 0, "seed": 7}}).encode()
req = urllib.request.Request("http://127.0.0.1:11434/api/generate", body,
                             {"Content-Type": "application/json"})
reply = json.load(urllib.request.urlopen(req, timeout=600))["response"]
(pathlib.Path(__file__).parent / f"model_reply_{name}.md").write_text(reply)
code = re.search(r"```python\n(.*?)```", reply, re.S).group(1)
(pathlib.Path(__file__).parent / f"ai_store_{name}.py").write_text(code)
print(f"model: qwen-coder-local (Qwen2.5-Coder-1.5B-Instruct, 4-bit, local)")
print(f"reply: {len(reply)} chars; code written to lesson_10_3/ai_store_{name}.py")
