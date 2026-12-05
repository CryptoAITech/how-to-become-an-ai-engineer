"""Put a user on a plan: python scripts/set_plan.py <username> <free|trial|eval>"""
import os
import sys

import psycopg

username, plan = sys.argv[1], sys.argv[2]
with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
    n = conn.execute("UPDATE users SET plan = %s WHERE username = %s", (plan, username)).rowcount
print(f"{username}: {plan}" if n else f"{username}: not found (sign in once first)")
