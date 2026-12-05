"""Run a .sql file against notes.db and print the result of every SELECT."""
import sqlite3
import sys

conn = sqlite3.connect("notes.db")
script = open(sys.argv[1], encoding="utf-8").read()

for statement in [s.strip() for s in script.split(";") if s.strip()]:
    cur = conn.execute(statement)
    if cur.description:  # it was a SELECT: print a small table
        cols = [d[0] for d in cur.description]
        rows = cur.fetchall()
        widths = [max(len(str(x)) for x in [c] + [r[i] for r in rows]) for i, c in enumerate(cols)]
        print("  ".join(c.ljust(w) for c, w in zip(cols, widths)))
        for r in rows:
            print("  ".join(str(x).ljust(w) for x, w in zip(r, widths)))
    else:
        words = statement.split()
        if cur.rowcount >= 0:
            print("ok:", words[0].upper(), "-", cur.rowcount, "row(s)")
        else:
            print("ok:", " ".join(words[:2]).upper(), words[-1] if words[0].upper() == "DROP" else words[2])
conn.commit()
