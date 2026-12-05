"""Northwind MCP server: exposes three read-only tools to any MCP client (stdio transport)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import nw6
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("northwind", log_level="ERROR")

@mcp.tool()
def get_order(order_id: str) -> str:
    """Look up a Northwind order by its id (ids look like A-1042). Returns item, status and delivery date."""
    return nw6.get_order(order_id)

@mcp.tool()
def search_help(query: str) -> str:
    """Search the Northwind help center for a policy: returns, shipping, warranty, payments."""
    return nw6.search_help(query)

@mcp.tool()
def list_orders(status: str) -> str:
    """List order ids with a given status: processing, shipped, delayed or delivered."""
    rows = nw6.db.execute("SELECT id FROM orders WHERE status = ?", (status.lower(),)).fetchall()
    return ", ".join(r[0] for r in rows) or f"no orders with status {status}"

if __name__ == "__main__":
    mcp.run()                                     # stdio: the client starts this file and talks over stdin/stdout
