from pydantic import ValidationError
from ticket import Ticket

good = '{"category": "billing", "priority": "high", "summary": "Charged twice"}'
bad = '{"category": "billing", "priority": "urgent"}'

print(Ticket.model_validate_json(good))

try:
    Ticket.model_validate_json(bad)
except ValidationError as e:
    for err in e.errors():
        print("error:", err["loc"], err["msg"])
