from mcp.server.fastmcp import FastMCP
mcp=FastMCP("This is my first prompt MCP file")

@mcp.prompt()
def learn_python(topic: str) -> str:
    """Generate a beginner-friendly Python learning prompt."""

    return f"""
    Teach me the Python topic: {topic}.

    Explain it in simple language.
    Give one practical example.
    Give me one practice question at the end.
    """

if __name__=="__main__":
    mcp.run()
    