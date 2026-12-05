from chat import ask, HISTORY, QUESTION

answer, n = ask(HISTORY + [QUESTION])                 # short-term memory: the whole history
print(f"full history ({len(HISTORY)} messages, {n} tokens in): {answer}")

answer, n = ask(HISTORY[-4:] + [QUESTION])            # sliding window: only the last 4 messages
print(f"last 4 only  ({n} tokens in): {answer}")
