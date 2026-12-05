def parse_tokens(raw: str) -> int:
    try:
        return int(raw)
    except ValueError:
        print(f"not a number: {raw!r}, using 0")
        return 0


print(parse_tokens("512"))
print(parse_tokens("lots"))

config = {"model": "demo-model"}
print(config.get("temperature", 0.7))   # default, no crash
print(config["temperature"])            # KeyError!
