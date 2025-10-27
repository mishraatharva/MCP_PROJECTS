# from fastmcp import FastMCP

from mcp.server.fastmcp.server import FastMCP
from tools.mcp_swot import test_api_endpoint
import requests

# mcp = FastMCP("swot analysis mcp ")


mcp = FastMCP(name="SWOT MCP Server", stateless_http=True)

@mcp.tool()
def swot_analysis():
    return test_api_endpoint()


if __name__ == "__main__":
    mcp.run()


# {
#   "mcpServers": {
#     "SWOT MCP Server": {
#       "command": "U:\\MCP\\swot_mcp\\.venv\\Scripts\\python.exe",
#       "args": [
#         "U:\\MCP\\swot_mcp\\main.py"
#       ]
#     }
#   }
# }
