from __future__ import annotations

import os
import time

import requests
from dotenv import load_dotenv


class BaseScraper:
    """Base HTTP scraper with retry-friendly settings."""

    def __init__(self) -> None:
        load_dotenv()
        self.request_delay = float(os.getenv("REQUEST_DELAY", "2"))
        self.max_pages = int(os.getenv("MAX_PAGES", "5"))
        self.user_agent = os.getenv("USER_AGENT", "custom")
        self.base_url = os.getenv("BASE_URL", "https://example.com/products")

        self._session = requests.Session()
        self._session.headers.update({"User-Agent": self.user_agent})

    def fetch(self, url: str, timeout: float = 20.0) -> str:
        response = self._session.get(url, timeout=timeout)
        response.raise_for_status()
        time.sleep(self.request_delay)
        return response.text
