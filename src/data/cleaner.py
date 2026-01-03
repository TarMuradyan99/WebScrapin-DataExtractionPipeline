from __future__ import annotations

from typing import Iterable, Dict, List


def clean_records(records: Iterable[Dict[str, str]]) -> List[Dict[str, str]]:
    """Normalize whitespace and drop empty titles."""

    cleaned = []
    for record in records:
        title = (record.get("title") or "").strip()
        if not title:
            continue
        record["title"] = " ".join(title.split())
        cleaned.append(record)

    return cleaned
