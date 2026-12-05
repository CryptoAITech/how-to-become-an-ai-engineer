from chatlog.store import add_message, connect, recent


def test_add_and_recent():
    conn = connect()
    add_message(conn, "ana", "user", "hi")
    add_message(conn, "ana", "assistant", "hello")
    add_message(conn, "bo", "user", "other user")
    assert recent(conn, "ana") == [("user", "hi"), ("assistant", "hello")]


def test_recent_limit():
    conn = connect()
    for i in range(10):
        add_message(conn, "ana", "user", f"m{i}")
    assert [t for _, t in recent(conn, "ana", 3)] == ["m7", "m8", "m9"]
