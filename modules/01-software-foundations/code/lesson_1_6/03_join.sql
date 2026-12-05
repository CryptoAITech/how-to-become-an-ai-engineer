SELECT users.name, chats.topic, chats.tokens
FROM chats
JOIN users ON users.id = chats.user_id
ORDER BY chats.tokens DESC
LIMIT 4;
