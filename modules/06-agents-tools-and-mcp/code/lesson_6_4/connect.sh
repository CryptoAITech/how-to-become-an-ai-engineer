# Connect the Northwind MCP server to Claude Code (run from this module's code/ folder; stdio is the default transport)
claude mcp add --transport stdio northwind -- "$PWD/.venv/bin/python" "$PWD/lesson_6_4/server.py"
claude mcp list
