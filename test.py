from scanner.fetcher import fetch_url
from scanner.parser import parse_html
import asyncio

html = asyncio.run(fetch_url("https://example.com"))
data = parse_html(html, "https://example.com")
print(data)
