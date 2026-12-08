from fastmcp import FastMCP
import json
import random

mcp = FastMCP("Simple Calculator MCP")


@mcp.tool
def Add_Numbers(a: int, b: int) -> int:
    """Add two integers and return their sum.

    Args:
        a: First integer.
        b: Second integer.

    Returns:
        The sum of the two integers.
    """
    return a + b


@mcp.tool
def Generate_Random(min: int = 1, max: int = 100) -> int:
    """Generate a random integer between min and max, inclusive.

    Args:
        min: Lower bound (inclusive).
        max: Upper bound (inclusive).

    Returns:
        A random integer within the requested range.

    Raises:
        ValueError: If min is greater than max.
    """
    if min > max:
        raise ValueError("min must be less than or equal to max")

    return random.randint(min, max)


@mcp.resource("info://serve")
def Server_Info() -> str:
    """Return metadata about this MCP server as formatted JSON."""
    info = {
        "name": "Simple Calculator MCP Server",
        "version": "1.0.0",
        "description": "A demonstration MCP server exposing basic math tools.",
        "tools": ["Add_Numbers", "Generate_Random"],
        "author": "Farhan Naeem",
    }
    return json.dumps(info, indent=4)


if __name__ == "__main__":
    mcp.run(transport="http", host="localhost", port=8000)
