"""Builds a one-page portfolio site from projects.json into public/ (ready for GitHub Pages; not published here)."""
import html
import json
from pathlib import Path

HERE = Path(__file__).parent
projects = json.loads((HERE / "projects.json").read_text())


def card(p):
    proof = "".join(f"<li>{html.escape(x)}</li>" for x in p["proof"])
    return (f'<article><div class="tag">{html.escape(p["tag"])}</div><h2>{html.escape(p["name"])}</h2>'
            f'<p>{html.escape(p["what"])}</p><ul>{proof}</ul>'
            f'<a href="https://github.com/your-username/{p["repo"]}">Code + README →</a></article>')


page = (HERE / "template.html").read_text().replace("{{cards}}", "\n".join(card(p) for p in projects))
(HERE / "public").mkdir(exist_ok=True)
(HERE / "public/index.html").write_text(page)
print(f"public/index.html: {len(projects)} projects")
