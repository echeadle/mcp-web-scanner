# scanner/utils.py
import re
from urllib.parse import urlparse
from datetime import datetime

# Simple color codes for CLI logs
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def log(message: str, level: str = "info") -> None:
    """
    Simple color-coded logger.
    """
    timestamp = datetime.utcnow().strftime("%H:%M:%S")
    color = {
        "info": GREEN,
        "warn": YELLOW,
        "error": RED
    }.get(level, GREEN)

    print(f"{color}[{timestamp}] [{level.upper()}] {message}{RESET}")

def validate_url(url: str) -> bool:
    """
    Validates that a URL is properly formatted and uses http/https.
    """
    parsed = urlparse(url)
    if not parsed.scheme.startswith("http"):
        return False
    if not parsed.netloc:
        return False
    # Disallow obvious non-web schemes or suspicious input
    if re.match(r"^(javascript:|data:|file:)", url, re.I):
        return False
    return True

def truncate_text(text: str, length: int = 200) -> str:
    """
    Truncate long text safely for preview.
    """
    if len(text) > length:
        return text[:length] + "..."
    return text
