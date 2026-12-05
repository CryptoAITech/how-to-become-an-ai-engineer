from nw6 import get_order, search_help

TOOLS = [
    {"type": "function", "name": "get_order",
     "description": "Look up a Northwind order by its id (ids look like A-1042). Returns item, status and delivery date.",
     "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}},
    {"type": "function", "name": "search_help",
     "description": "Search the Northwind help center for a policy: returns, shipping, warranty, payments.",
     "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
]
FUNCS = {"get_order": get_order, "search_help": search_help}     # name the model asks for -> real Python function
SYSTEM = ("You are Northwind's support assistant. Call a tool whenever the question is about a specific order "
          "or a store policy. Answer directly only for small talk.")
