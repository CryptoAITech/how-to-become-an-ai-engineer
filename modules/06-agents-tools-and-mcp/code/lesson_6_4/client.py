import asyncio, sys
from mcp import Client, StdioServerParameters

async def main():
    server = StdioServerParameters(command=sys.executable, args=["server.py"])
    async with Client(server) as mcp:
        for t in (await mcp.list_tools()).tools:                     # discover: what can this server do?
            print("tool:", t.name, "-", t.description[:55])
        r = await mcp.call_tool("list_orders", {"status": "delayed"})  # call one, like any client would
        print("list_orders(delayed) ->", r.content[0].text[:62])
        r = await mcp.call_tool("get_order", {"order_id": "B-2291"})
        print("get_order(B-2291) ->", r.content[0].text[:62])

asyncio.run(main())
