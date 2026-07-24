from fastmcp import FastMCP
import random
import json

mcp = FastMCP("Simple Calculator MCP")

@mcp.tool
def Add_Numbers(a: int, b: int) -> int:
    """Add Two Numbers

    Args:
      a: First Number
      b: Second Number

    Returns:
      The sum of the two numbers.
    """

    return a + b

@mcp.tool
def Generate_Random(min: int = 1, max: int = 100) -> int:
    """Generate a Random Number

    Args:
      min: Minimum Number
      max: Maximum Number

    Returns:
      A random number between min and max.
    """

    return random.randint(min, max)

@mcp.resource("info://serve")
def Server_Info() -> str:
    """Get Server Info

    Returns:
      A JSON string containing server information.
    """
    info = {
        "name": "Simple Calculator Server.",
        "version": "1.0.0",
        "description": "A Basic MCP server with math tools.",
        "tools": ["Add_Numbers", "Generate_Random"],
        "author": "Farhan Shah"
    }
    return json.dumps(info, indent=4)

if __name__ == "__main__":
    mcp.run(transport="http", host="localhost", port=8000)