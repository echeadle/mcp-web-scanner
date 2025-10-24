# server.py
import asyncio
from mcp.server import Server
from mcp import Tool
from scanner.fetcher import fetch_url
from scanner.parser import parse_html
from scanner.utils import log, validate_url

async def scan_url_tool(url: str) -> dict:
    log(f"Received scan request for: {url}")

    if not validate_url(url):
        return {"status": "error", "message": "Invalid or unsupported URL."}

    try:
        html = await fetch_url(url)
        data = parse_html(html, url)
        log(f"Scan successful: {url}")
        return {"status": "success", "data": data}
    except Exception as e:
        log(f"Scan failed: {e}", level="error")
        return {"status": "error", "message": str(e)}

# Initialize the MCP server and register tools
server = Server(name="web_scanner_mcp", tools=[scan_url_tool])


if __name__ == "__main__":
    asyncio.run(server.run())
