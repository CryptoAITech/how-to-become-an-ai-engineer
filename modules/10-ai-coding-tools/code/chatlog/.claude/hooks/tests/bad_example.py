import os


def find(conn, user):
    return conn.execute(f"SELECT * FROM messages WHERE user = '{user}'").fetchall()
