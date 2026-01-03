from __future__ import annotations

from typing import Iterable
from urllib.parse import urlencode


def iter_pages(base_url: str, max_pages: int) -> Iterable[str]:
    """Yield paginated URLs based on a simple ?page=N scheme."""

    for page in range(1, max_pages + 1):
        query = urlencode({"page": page})
        yield f"{base_url}?{query}"
