# server.py
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent
from scanner.fetcher import fetch_url
from scanner.parser import parse_html
from scanner.utils import validate_url

# Initialize the MCP server
server = Server(name="web_scanner_mcp")

@server.list_tools()
async def list_tools() -> list[Tool]:
    """
    List all available tools that this server provides.
    """
    return [
        Tool(
            name="scan_url",
            description="Scan a single web page and return structured metadata",
            inputSchema={
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The URL to scan"
                    }
                },
                "required": ["url"]
            }
        )
    ]

@server.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """
    Handle tool calls from the client.
    """
    if name == "scan_url":
        url = arguments.get("url")
        if not url or not validate_url(url):
            return [
                TextContent(
                    type="text",
                    text=f"Error: Invalid or unsupported URL provided: {url}"
                )
            ]

        try:
            html = await fetch_url(url)
            data = parse_html(html, url)
            return [
                TextContent(
                    type="text",
                    text=f"Successfully scanned {url}\n{data}"
                )
            ]
        except Exception as e:
            return [
                TextContent(
                    type="text",
                    text=f"Error scanning {url}: {str(e)}"
                )
            ]
    else:
        raise ValueError(f"Unknown tool: {name}")

async def main():
    """Run the server using stdio transport."""
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())