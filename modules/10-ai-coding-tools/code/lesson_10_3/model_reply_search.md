```python
"""Store and read chat messages in SQLite."""

import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY,
    user TEXT NOT NULL,
    role TEXT NOT NULL,
    text TEXT NOT NULL
)
"""


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute(SCHEMA)
    return conn


def add_message(conn: sqlite3.Connection, user: str, role: str, text: str) -> int:
    cur = conn.execute(
        "INSERT INTO messages (user, role, text) VALUES (?, ?, ?)", (user, role, text)
    )
    conn.commit()
    return cur.lastrowid


def recent(conn: sqlite3.Connection, user: str, n: int = 5) -> list[tuple[str, str]]:
    rows = conn.execute(
        "SELECT role, text FROM messages WHERE user = ? ORDER BY id DESC LIMIT ?",
        (user, n),
    ).fetchall()
    return list(reversed(rows))


def search_messages(conn: sqlite3.Connection, user: str, keyword: str) -> list[tuple[str, str]]:
    rows = conn.execute(
        "SELECT role, text FROM messages WHERE user = ? AND text LIKE ?", (user, f"%{keyword}%")
    ).fetchall()
    return rows
```