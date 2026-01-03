from __future__ import annotations

from typing import List, Dict

from bs4 import BeautifulSoup


def parse_products(html: str, source_url: str) -> List[Dict[str, str]]:
    """Parse product cards from HTML using placeholder selectors."""

    soup = BeautifulSoup(html, "html.parser")
    items = []

    for card in soup.select(".product"):
        title = (card.select_one(".title") or {}).get_text(strip=True)
        price = (card.select_one(".price") or {}).get_text(strip=True)
        rating = (card.select_one(".rating") or {}).get_text(strip=True)
        url_tag = card.select_one("a")
        url = url_tag["href"] if url_tag and url_tag.has_attr("href") else ""

        items.append(
            {
                "title": title,
                "price": price,
                "rating": rating,
                "url": url,
                "source": source_url,
            }
        )

    return items
