# server.py

import asyncio
import os
from fastmcp import FastMCP

mcp = FastMCP("Calculator MCP Server")


@mcp.tool()
def add(a: int, b: int) -> int:
    """
    Add two numbers and return the result.

    Args:
        a: First number
        b: Second number

    Returns:
        Sum of a and b
    """
    return a + b


if __name__ == "__main__":
    asyncio.run(
        mcp.run_async(
            transport="streamable-http",
            host="127.0.0.1",
            port=int(os.getenv("PORT", 8000))
        )
    )
