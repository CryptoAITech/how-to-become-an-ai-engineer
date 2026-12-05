# Pretend production traffic: replay the 40 questions from lesson 9.4 against the running API, one after another.
import sys, httpx
traffic = [l.strip().split("|")[1] for l in open("lesson_9_4/traffic.txt") if l.strip()]
codes = {}
for i, q in enumerate(traffic, 1):
    try:
        status = httpx.post("http://127.0.0.1:8080/ask", json={"question": q}, timeout=60).status_code
    except httpx.HTTPError:
        status = "no response"
    codes[status] = codes.get(status, 0) + 1
    if i % 10 == 0: print(f"{i} requests sent  {codes}")
