"""A pre-flight check before you pin a repo: the things a reviewer notices in the first minute."""
import json
import re
import subprocess
import sys
from pathlib import Path

repo, meta = Path(sys.argv[1]), json.loads(Path(sys.argv[2]).read_text())
readme = (repo / "README.md").read_text()
checks = {
    "description: one line": 0 < len(meta["description"]) and "\n" not in meta["description"],
    "topics: at most 20": len(meta["topics"]) <= 20,
    "topics: lowercase, digits, hyphens, max 50": all(re.fullmatch(r"[a-z0-9-]{1,50}", t) for t in meta["topics"]),
    "pinned: at most 6": len(meta["pinned"]) <= 6,
    "README: demo GIF": bool(re.search(r"!\[[^\]]*\]\([^)]+\.gif\)", readme)),
    "README: architecture diagram": "```mermaid" in readme,
    "README: results table": "## Results" in readme,
    "README: cost per request": "Cost per request" in readme,
    "README: what I'd do next": "## What I'd do next" in readme,
    "README: how to run": "## Run it" in readme,
    "LICENSE file": (repo / "LICENSE").exists(),
    ".env is git-ignored": subprocess.run(["git", "-C", str(repo), "check-ignore", "-q", ".env"]).returncode == 0,
    ".env never committed": not subprocess.run(["git", "-C", str(repo), "log", "--all", "--format=", "--name-only"],
                                               capture_output=True, text=True).stdout.count(".env\n"),
}
for name, ok in checks.items():
    print(f"{'ok ' if ok else 'FIX'}  {name}")
print(f"{sum(checks.values())}/{len(checks)} checks passed")
