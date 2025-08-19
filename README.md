# geo-mcp: Model Context Protocol (MCP) Server

This project is a new MCP server based on the official Model Context Protocol (MCP) specification and the template at https://github.com/chris-page-gov/github-mcp-server.git.

## What is MCP?
MCP (Model Context Protocol) is an open protocol that standardizes how applications provide context to large language models (LLMs). MCP servers expose tools, resources, and prompts to AI applications, enabling powerful, composable workflows.

- [MCP Specification](https://modelcontextprotocol.io/specification/2025-06-18/index)
- [Official SDKs](https://modelcontextprotocol.io/docs/sdk)
- [Reference Servers](https://github.com/modelcontextprotocol/servers)

## Project Structure
- `.github/copilot-instructions.md`: Copilot automation and project checklist
- `.vscode/mcp.json`: MCP server configuration for local development
- `src/`: Source code for the MCP server implementation
- `README.md`: Project documentation (this file)

## Quickstart

1. **Install Node.js (v18+) and npm**
2. **Install dependencies:**
   ```bash
   npm install
   ```
3. **Build the project:**
   ```bash
   npm run build
   ```
4. **Run the MCP server:**
   ```bash
   npm start
   ```

## MCP Server Configuration

To use this server with an MCP-compatible client (e.g., Claude Desktop, VS Code, etc.), add the following to your configuration:

```json
{
  "servers": {
    "geo-mcp": {
      "type": "stdio",
      "command": "node",
      "args": ["/ABSOLUTE/PATH/TO/build/index.js"]
    }
  }
}
```

Replace `/ABSOLUTE/PATH/TO/build/index.js` with the actual path to your built server entry point.

## References
- [MCP Server Quickstart](https://modelcontextprotocol.io/quickstart/server)
- [TypeScript SDK Documentation](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Architecture](https://modelcontextprotocol.io/docs/learn/architecture)

---

This project is scaffolded for rapid MCP server development. See `.github/copilot-instructions.md` for automation and checklist.
