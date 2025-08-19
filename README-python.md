# geo_mcp: Model Context Protocol (MCP) Server (Python)

This is a Python MCP server scaffold using the official MCP SDK. See https://github.com/modelcontextprotocol/python-sdk for details.

## Quickstart

1. (Inside the devcontainer) Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install "mcp[cli]" httpx
   ```
3. Run the server:
   ```bash
   python geo_mcp/server.py
   ```

## References
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP Server Quickstart](https://modelcontextprotocol.io/quickstart/server)
