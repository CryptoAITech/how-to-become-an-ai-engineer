from chatlog.store import add_message, connect, search_messages


def make():
    conn = connect()
    add_message(conn, "ana", "user", "refund for order 7")
    add_message(conn, "bo", "user", "refund please")
    add_message(conn, "ana", "assistant", "refund sent")
    add_message(conn, "ana", "user", "100% happy now")
    return conn


def test_finds_matches_oldest_first():
    rows = search_messages(make(), "ana", "refund")
    assert rows == [("user", "refund for order 7"), ("assistant", "refund sent")]


def test_ignores_other_users():
    assert all("please" not in t for _, t in search_messages(make(), "ana", "refund"))


def test_percent_is_plain_text():
    assert search_messages(make(), "ana", "%") == [("user", "100% happy now")]


def test_quote_is_safe():
    assert search_messages(make(), "ana", "' OR '1'='1") == []
