name = "Ada"                 # str  (text)
tokens = 1200                # int  (whole number)
price_per_1k = 0.5           # float (made-up demo price)
is_ready = True              # bool (True / False)

cost = tokens / 1000 * price_per_1k
print(f"{name}: {tokens} tokens costs ${cost:.2f}")

tags = ["python", "ai", "api"]          # list
user = {"name": name, "level": 3}       # dict
print(tags[0], len(tags), user["name"])
print(type(tokens), type(cost), type(user))
