DROP TABLE IF EXISTS chats;
DROP TABLE IF EXISTS users;
CREATE TABLE users (
  id      INTEGER PRIMARY KEY,
  name    TEXT NOT NULL,
  country TEXT
);
CREATE TABLE chats (
  id      INTEGER PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  topic   TEXT,
  tokens  INTEGER
);
INSERT INTO users (name, country) VALUES
  ('Ada', 'UK'), ('Bruno', 'BR'), ('Chen', 'SG'), ('Dara', 'BR');
INSERT INTO chats (user_id, topic, tokens) VALUES
  (1, 'rag', 820), (1, 'agents', 1430), (2, 'python', 310),
  (3, 'rag', 2210), (4, 'sql', 90), (2, 'rag', 640);
