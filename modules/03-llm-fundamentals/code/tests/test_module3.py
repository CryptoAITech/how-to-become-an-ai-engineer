"""Checks for the Module 3 code (offline parts; no API key, no server needed)."""
import os, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, d) for d in ('lesson_3_2', 'lesson_3_4')]
import tiktoken
from pydantic import ValidationError
from prices import PRICES
from ticket import Ticket
enc = tiktoken.get_encoding("o200k_base"); n = 0
def check(cond, msg):
    global n; assert cond, msg; n += 1
check(enc.encode("Hello world") == [13225, 2375], "o200k ids")
check([enc.decode([i]) for i in enc.encode("unbelievable")] == ["un", "bel", "ievable"], "pieces")
check(all(o == 5 * i for i, o in PRICES.values()), "every listed output price is 5x input")
check(PRICES["gpt-6.2-astra"][0] / PRICES["gpt-6-luna"][0] == 80, "80x input price range")
check(Ticket.model_validate_json('{"category":"bug","priority":"low","summary":"x"}').category == "bug", "valid ticket")
try: Ticket.model_validate_json('{"category":"bug","priority":"urgent","summary":"x"}'); check(False, "should fail")
except ValidationError: check(True, "")
try: Ticket(category="bug", priority="low", summary="x" * 81); check(False, "too long")
except ValidationError: check(True, "")
cost = (658 * 2.00 + 300 * 10.00) / 1e6 * 60000
check(abs(cost - 258.96) < 0.01, "monthly cost math")
check(set(Ticket.model_json_schema()["required"]) == {"category", "priority", "summary"}, "schema required")
print(f"{n} checks passed")
