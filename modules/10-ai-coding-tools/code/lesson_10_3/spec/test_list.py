import pytest

from chatlog.store import add_message, connect, list_messages


def test_sort_by_role():
    conn = connect()
    add_message(conn, "ana", "user", "b")
    add_message(conn, "ana", "assistant", "a")
    assert [r for r, _ in list_messages(conn, "ana", "role")] == ["assistant", "user"]


def test_rejects_unknown_column():
    with pytest.raises(ValueError):
        list_messages(connect(), "ana", "id; DROP TABLE messages")
