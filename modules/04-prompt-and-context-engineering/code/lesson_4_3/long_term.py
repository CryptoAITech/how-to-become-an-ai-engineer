import json
from pydantic import BaseModel
from chat import client, MODEL, ask, TURNS

class Facts(BaseModel):
    user_name: str
    project: str
    database: str

convo = "\n".join(f"{role}: {text}" for role, text in TURNS)
facts = client.responses.parse(model=MODEL, input=convo, text_format=Facts,
                               instructions="Extract facts about the user from the conversation.").output_parsed
json.dump(facts.model_dump(), open("memory.json", "w"))                      # end of session 1: save
print("saved:", open("memory.json").read())

memory = json.load(open("memory.json"))                                      # session 2, days later: load
answer, n = ask([{"role": "user", "content": "What am I building, and with which database?"}],
                system=f"Answer in one short sentence. Known facts about the user: {json.dumps(memory)}")
print(f"new session ({n} tokens in): {answer}")
