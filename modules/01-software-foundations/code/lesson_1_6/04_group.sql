SELECT users.name,
       COUNT(*)           AS chats,
       SUM(chats.tokens)  AS total_tokens
FROM chats
JOIN users ON users.id = chats.user_id
GROUP BY users.name
ORDER BY total_tokens DESC;
