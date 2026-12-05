import textwrap
from chat import ask, TURNS, HISTORY, QUESTION

old = "\n".join(f"{role}: {text}" for role, text in TURNS[:6])     # turns that fell out of the window
summary, _ = ask(old, system="Summarize this conversation in at most two sentences. "
                             "Keep names, decisions and facts about the user.", max_tokens=80)
print("summary:\n" + textwrap.fill(summary, 84) + "\n")

system = "Answer in one short sentence.\nSummary of the earlier conversation: " + summary
answer, n = ask(HISTORY[-2:] + [QUESTION], system=system)            # summary + last 2 messages
print(f"summary + last 2 ({n} tokens in): {answer}")
