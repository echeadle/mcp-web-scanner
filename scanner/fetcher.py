# scanner/fetcher.py
import aiohttp
import asyncio
from aiohttp import ClientError, ClientTimeout

DEFAULT_HEADERS = {
    "User-Agent": "MCP-WebScanner/1.0 (+https://example.com)"
}

async def fetch_url(url: str, timeout: int = 10) -> str:
    """
    Asynchronously fetch HTML content from a given URL.
    
    Args:
        url (str The target URL to fetch.
        timeout (int): Timeout in seconds (default: 10)
    
    Returns:
        str: The HTML content of the fetched page.
    """
    try:
        async with aiohttp.ClientSession(headers=DEFAULT_HEADERS, timeout=ClientTimeout(total=timeout)) as session:
            async with session.get(url) as response:
                if response.status != 200:
                    raise Exception(f"Non-200 status code: {response.status}")
                html = await response.text(errors="ignore")
                return html
    except asyncio.TimeoutError:
        raise Exception("Request timed out.")
    except ClientError as e:
        raise Exception(f"Client error: {e}")
    except Exception as e:
        raise Exception(f"Unexpected error: {e}")
