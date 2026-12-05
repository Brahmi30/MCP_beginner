import mcp.server.fastmcp as FastMCP
mcp=FastMCP.FastMCP("This is my first resorce MCP file")

@mcp.resource("info://project")
def project_info()->str:
    """provides info about MCP projects"""
    return "MCP folder in projects contains all the files related to MCP including resources and basic code of how API is called while using MCP server and how to create tools in MCP server"
if __name__=="__main__":
    mcp.run()
