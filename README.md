# 🧠 MCP Web Scanner — Basic Mode

An **MCP-compatible Python server** that scans a single web page, extracts metadata, and returns structured JSON results.  
Perfect for integrating web intelligence into Model Context Protocol (MCP) environments.

---

## 🚀 Features

-   Asynchronous web fetching via `aiohttp`
-   HTML parsing with `BeautifulSoup4`
-   Metadata extraction (`<title>`, `<meta>`, and `<a href>`)
-   Safe URL validation and color-coded logging
-   Fully MCP-compliant server with a single tool: `scan_url(url)`

---

## 📁 Project Structure

```txt
mcp-web-scanner/
├── server.py
├── scanner/
│   ├── __init__.py
│   ├── fetcher.py
│   ├── parser.py
│   └── utils.py
├── requirements.txt
└── README.md
```
