# Another rung people forget: a bigger model with the same rules prompt (Qwen2.5-1.5B-Instruct, still local).
import sys, json; sys.path.insert(0, "common"); sys.path.insert(0, "lesson_8_1")
from model import load
from prompting import RULES, run
from route import load as data
tok, model = load(base="Qwen/Qwen2.5-1.5B-Instruct")
run("bigger_1.5B", lambda t: [{"role": "system", "content": RULES}, {"role": "user", "content": t}], tok, model, data("test_tickets.jsonl"))
