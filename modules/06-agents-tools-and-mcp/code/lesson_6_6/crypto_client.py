import asyncio, sys
import textwrap
from mcp import Client, StdioServerParameters

async def main():
    async with Client(StdioServerParameters(command=sys.executable, args=["crypto_mcp.py"])) as mcp:
        print("tools:", [t.name for t in (await mcp.list_tools()).tools])
        for name, args in [("get_price", {"coins": "bitcoin,ethereum,notacoin"}), ("top_coins", {"n": 3}),
                           ("portfolio_value", {}), ("get_price", {"coins": "bitcoin; rm -rf /"})]:
            r = await mcp.call_tool(name, args)
            print(f"{name}({args}) ->", "ERROR" if r.is_error else "ok")
            print(textwrap.fill(r.content[0].text[:250], 84, initial_indent="   ", subsequent_indent="   "))

asyncio.run(main())
