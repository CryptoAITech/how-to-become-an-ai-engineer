import asyncio
from openai import AsyncOpenAI
from agents import Agent, ModelSettings, Runner, function_tool, set_default_openai_client, set_tracing_disabled
import nw6

set_default_openai_client(AsyncOpenAI(base_url="http://127.0.0.1:8800/v1", api_key="local"))  # real use: delete
set_tracing_disabled(True)                                                                     # (no OpenAI key here)
@function_tool
def get_order(order_id: str) -> str:
    """Look up a Northwind order by its id (ids look like A-1042)."""
    return nw6.get_order(order_id)
@function_tool
def search_help(query: str) -> str:
    """Search the Northwind help center for a policy."""
    return nw6.search_help(query)

agent = Agent(name="Northwind support", model=nw6.MODEL, tools=[get_order, search_help],
              instructions="Call a tool for any order or policy question.",
              model_settings=ModelSettings(tool_choice="required"))     # the SDK resets this after a tool call

result = asyncio.run(Runner.run(agent, "Where is my order A-1042?", max_turns=5))
for item in result.new_items: print(type(item).__name__)
nw6.show("A: ", result.final_output)
