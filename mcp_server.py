"""Stage 2 - MCP server with one tool: search_articles.

Claude (the client) starts this script and talks to it over stdio.
IMPORTANT: never print() in an stdio MCP server. stdout is the protocol
channel, so stray prints break the connection. Log to stderr instead.

Test it:      mcp dev mcp_server.py      (opens the MCP Inspector in your browser)
Run directly: python mcp_server.py       (waits silently for a client; Ctrl+C to stop)
"""
from mcp.server import MCPServer

import search

mcp = MCPServer("article-search")


@mcp.tool()
def search_articles(keyword: str, limit: int = 5) -> list[dict]:
    """Search the local article library by keyword.

    Returns the best-matching articles with id, title, match count and a
    snippet around the first match. Use a short keyword like "SLA" or "AWS".
    """
    return search.search_articles(keyword, limit)


if __name__ == "__main__":
    mcp.run()  # stdio transport by default
