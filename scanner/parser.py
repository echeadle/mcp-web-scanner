# scanner/parser.py
from bs4 import BeautifulSoup
from urllib.parse import urljoin

def parse_html(html: str, base_url: str) -> dict:
    """
    Parse HTML and extract metadata + links.

    Args:
        html (str): Raw HTML source.
        base_url (str): URL used for resolving relative links.

    Returns:
        dict: Parsed data with title, description, and links.
    """
    soup = BeautifulSoup(html, "html.parser")

    # Extract <title>
    title_tag = soup.find("title")
    title = title_tag.text.strip() if title_tag else None

    # Extract <meta name="description">
    desc_tag = soup.find("meta", attrs={"name": "description"})
    description = desc_tag["content"].strip() if desc_tag and desc_tag.get("content") else None

    # Extract all <a href> links and resolve relative URLs
    links = []
    for a_tag in soup.find_all("a", href=True):
        href = a_tag["href"].strip()
        absolute_url = urljoin(base_url, href)
        links.append(absolute_url)

    # Remove duplicates while preserving order
    seen = set()
    unique_links = [l for l in links if not (l in seen or seen.add(l))]

    return {
        "title": title,
        "description": description,
        "num_links": len(unique_links),
        "links": unique_links[:50]  # limit to first 50 for brevity
    }
