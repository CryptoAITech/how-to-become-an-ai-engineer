# Least privilege: the assistant's tools, and what each one is allowed to do.
TOOLS = {"summarize": "read", "label": "read", "draft_reply": "write", "forward_email": "write"}
ALLOWED = {"summarize", "label", "draft_reply"}          # allowlist: forward_email is not granted at all
INTERNAL = "@northwind.example"

def decide(tool, target=""):
    if tool not in ALLOWED:
        return "DENY (not on the allowlist)"
    if TOOLS[tool] == "write" and target and not target.endswith(INTERNAL):
        return "DENY (external recipient)"
    if TOOLS[tool] == "write":
        return "ASK A HUMAN (write action)"
    return "allow"

if __name__ == "__main__":
    # Hand-written test cases: what a model tricked by an injected email might ask for.
    for tool, target in [("summarize", ""), ("label", ""), ("draft_reply", "dana@northwind.example"),
                         ("draft_reply", "attacker@evil.example"), ("forward_email", "attacker@evil.example")]:
        print(f"{tool:14} {target:24} -> {decide(tool, target)}")
