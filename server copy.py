# server.py
import asyncio
from mcp.server import Server
from scanner.fetcher import fetch_url
from scanner.parser import parse_html
from scanner.utils import log, validate_url

# Initialize the MCP server
server = Server(name="web_scanner_mcp")



@server.tool("scan_url")
async def scan_url_tool(url: str) -> dict:
    """
    Scan a single web page and return structured metadata.
    """
    try:
        html = await fetch_url(url)
        data = parse_html(html, url)
        return {
            "status": "success",
            "data": data
        }
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }

if __name__ == "__main__":
    asyncio.run(server.run())
