from fastmcp import FastMCP

mcp = FastMCP("FastMCP Server for SQLAgent IPL Analytics MCP Server Demo")

# @mcp.tool()
# def query_player_stats()

@mcp.tool()
def query_match_stats():
    return "SELECT * FROM MatchStats LIMIT 5;"



if __name__ == "__main__":
     mcp.run(transport='stdio')