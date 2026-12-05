
from mcp.server.fastmcp import FastMCP

# Create an MCP server
mcp = FastMCP("My First MCP Server")

# Create our first tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers."""
    return a + b

# Create another tool
@mcp.tool()
def greet(name: str) -> str:
    """Greet a person by name."""
    return f"Hello {name}! Welcome to MCP."

@mcp.tool()
def bye(name: str)-> str:
    return f"Goodbye PYARI {name}.I would like to see you again,janu!"
# Start the server

@mcp.tool()
def multiply(a: int,b: int)->str:
    return f"multiplication of {a} and {b} is {a*b}"
if __name__ == "__main__":
    mcp.run()
