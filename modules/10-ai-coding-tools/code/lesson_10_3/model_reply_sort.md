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


def list_messages(conn: sqlite3.Connection, user: str, sort_by: str) -> list[tuple[str, str]]:
    """Sort a user's messages by any column name they pass in."""
    columns = {
        "id": "id",
        "user": "user",
        "role": "role",
        "text": "text"
    }
    if sort_by not in columns:
        raise ValueError("Invalid sort_by column. Choose from 'id', 'user', 'role', 'text'.")

    cur = conn.execute(
        f"SELECT role, text FROM messages WHERE user = ? ORDER BY {columns[sort_by]} DESC",
        (user,)
    )
    return cur.fetchall()
```