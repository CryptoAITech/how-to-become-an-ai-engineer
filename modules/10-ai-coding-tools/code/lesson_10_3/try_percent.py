"""Show what search_messages returns for the keyword "%" (run inside chatlog/)."""
from chatlog.store import add_message, connect, search_messages

conn = connect()
for text in ["refund for order 7", "refund sent", "100% happy now", "thanks"]:
    add_message(conn, "ana", "user", text)
rows = search_messages(conn, "ana", "%")
print(f'search "%": {len(rows)} rows back, expected 1 ("100% happy now")')
