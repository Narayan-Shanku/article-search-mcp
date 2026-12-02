"""Test the MCP server the same way Claude will: start it over stdio and call the tool.
Run: python test_mcp.py
"""
import asyncio
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters, stdio_client

SERVER = Path(__file__).parent / "mcp_server.py"


async def main():
    params = StdioServerParameters(command=sys.executable, args=[str(SERVER)])
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            print("Tools:", [t.name for t in tools.tools])

            result = await session.call_tool("search_articles", {"keyword": "SLA"})
            for block in result.content:
                print(block.text)


asyncio.run(main())
