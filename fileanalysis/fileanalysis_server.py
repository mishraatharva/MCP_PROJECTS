from mcp.server.fastmcp.server import FastMCP
from insights import get_llm_insights

mcp = FastMCP("medical disgnosis custom mcp", stateless_http=True)

@mcp.tool()
def analyze_file(text):
    return get_llm_insights(text[:5000])

if __name__ == "__main__":
    mcp.run()

