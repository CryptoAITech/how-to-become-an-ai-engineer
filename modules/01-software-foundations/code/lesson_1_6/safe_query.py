import sqlite3

conn = sqlite3.connect("notes.db")
user_input = "BR' OR '1'='1"  # what an attacker might type

# BAD: pasting input into the SQL string
bad = f"SELECT name FROM users WHERE country = '{user_input}'"
print("unsafe:", conn.execute(bad).fetchall())

# GOOD: let the driver pass the value separately
good = "SELECT name FROM users WHERE country = ?"
print("safe:  ", conn.execute(good, (user_input,)).fetchall())
