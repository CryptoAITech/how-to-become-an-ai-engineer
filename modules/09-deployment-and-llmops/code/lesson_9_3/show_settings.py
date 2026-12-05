# Load the settings exactly as the app does at startup, and show them. The key is never printed.
import sys; sys.path.insert(0, "app")
from dataclasses import fields
from settings import load
s = load()
for f in fields(s):
    print(f"{f.name:<15} {getattr(s, f.name) if f.repr else '(set, hidden)'}")
