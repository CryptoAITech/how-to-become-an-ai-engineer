import asyncio, os, sys
from openai import AsyncOpenAI
from agents import Agent, ModelSettings, Runner, set_default_openai_client, set_tracing_disabled
from agents.mcp import MCPServerStdio
from nw6 import show

set_default_openai_client(AsyncOpenAI(base_url="http://127.0.0.1:8800/v1", api_key="local")); set_tracing_disabled(True)

async def main():
    params = {"command": sys.executable, "args": ["server.py"], "env": dict(os.environ)}
    async with MCPServerStdio(params=params, client_session_timeout_seconds=60) as northwind:
        agent = Agent(name="Northwind support", model="qwen2.5-0.5b-instruct", mcp_servers=[northwind],
                      instructions="Call a tool for any order or policy question.",
                      model_settings=ModelSettings(tool_choice="required"))
        for q in ["Which orders are delayed right now?", "Do you ship to Canada?"]:
            result = await Runner.run(agent, q, max_turns=4)
            print("Q:", q)
            for i in result.new_items:
                if type(i).__name__ == "ToolCallItem": print("   calls:", i.raw_item.name, i.raw_item.arguments)
                if type(i).__name__ == "ToolCallOutputItem": print("   got:  ", str(i.output)[:62])
            show("   A: ", result.final_output)

asyncio.run(main())
