"""Per-user usage limits and the cost log, in Postgres."""
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta

import psycopg

SCHEMA = """
CREATE TABLE IF NOT EXISTS plans (name text PRIMARY KEY, daily_requests int NOT NULL, daily_tokens int NOT NULL);
INSERT INTO plans VALUES ('free', 20, 20000), ('trial', 3, 3000), ('eval', 1000, 1000000) ON CONFLICT DO NOTHING;
CREATE TABLE IF NOT EXISTS users (
  sub text PRIMARY KEY, username text NOT NULL, plan text NOT NULL DEFAULT 'free' REFERENCES plans);
CREATE TABLE IF NOT EXISTS requests (
  id bigserial PRIMARY KEY, sub text NOT NULL REFERENCES users, started_at timestamptz NOT NULL DEFAULT now(),
  status text NOT NULL DEFAULT 'started', model text, tokens_in int NOT NULL DEFAULT 0,
  tokens_out int NOT NULL DEFAULT 0, cost_usd numeric(12, 8) NOT NULL DEFAULT 0, first_token_ms int, total_ms int);
CREATE INDEX IF NOT EXISTS requests_sub_day ON requests (sub, started_at);
"""

TODAY = """SELECT count(*), coalesce(sum(tokens_in + tokens_out), 0), coalesce(sum(cost_usd), 0)
           FROM requests WHERE sub = %s AND started_at >= date_trunc('day', now(), 'UTC')"""


@dataclass
class Usage:
    plan: str
    requests_used: int
    requests_limit: int
    tokens_used: int
    tokens_limit: int
    cost_today_usd: float


class LimitReached(Exception):
    def __init__(self, usage):
        self.usage = usage
        midnight = (datetime.now(UTC) + timedelta(days=1)).replace(hour=0, minute=0, second=0, microsecond=0)
        self.retry_after = int((midnight - datetime.now(UTC)).total_seconds()) + 1


def init(dsn):
    with psycopg.connect(dsn) as conn:
        conn.execute(SCHEMA)


def _usage(conn, sub):
    plan, max_req, max_tok = conn.execute(
        "SELECT p.name, p.daily_requests, p.daily_tokens FROM users u JOIN plans p ON p.name = u.plan "
        "WHERE u.sub = %s FOR UPDATE OF u", (sub,)).fetchone()     # lock this user's row: one claim at a time
    n_req, n_tok, cost = conn.execute(TODAY, (sub,)).fetchone()
    return Usage(plan, n_req, max_req, int(n_tok), max_tok, float(cost))


def reserve(dsn, user):
    """Check today's usage and claim one request, in one transaction. Returns (request id, usage)."""
    with psycopg.connect(dsn) as conn:
        conn.execute("INSERT INTO users (sub, username) VALUES (%s, %s) ON CONFLICT (sub) DO NOTHING",
                     (user.sub, user.name))
        u = _usage(conn, user.sub)
        if u.requests_used >= u.requests_limit or u.tokens_used >= u.tokens_limit:
            raise LimitReached(u)
        rid = conn.execute("INSERT INTO requests (sub) VALUES (%s) RETURNING id", (user.sub,)).fetchone()[0]
        u.requests_used += 1
        return rid, u


def finish(dsn, rid, status, model, tokens_in, tokens_out, cost, first_token_ms, total_ms):
    with psycopg.connect(dsn) as conn:
        conn.execute("UPDATE requests SET status=%s, model=%s, tokens_in=%s, tokens_out=%s, cost_usd=%s, "
                     "first_token_ms=%s, total_ms=%s WHERE id=%s",
                     (status, model, tokens_in, tokens_out, cost, first_token_ms, total_ms, rid))


def today(dsn, user):
    with psycopg.connect(dsn) as conn:
        conn.execute("INSERT INTO users (sub, username) VALUES (%s, %s) ON CONFLICT (sub) DO NOTHING",
                     (user.sub, user.name))
        return _usage(conn, user.sub)
