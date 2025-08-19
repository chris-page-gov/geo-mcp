import logging
from mcp.server import Server

logging.basicConfig(level=logging.INFO)

# Example tool: Replace or extend with your own
async def ping_tool():
    return {"message": "pong"}

server = Server(
    name="geo-mcp",
    version="1.0.0",
    tools={
        "ping": {
            "description": "Health check tool",
            "input_schema": {},
            "output_schema": {"message": str},
            "handler": ping_tool,
        },
    },
    resources={},
    prompts={},
)

if __name__ == "__main__":
    # Run the server using stdio transport
    server.run(transport="stdio")
