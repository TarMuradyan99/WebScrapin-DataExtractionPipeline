from __future__ import annotations

from typing import Iterable, Dict

import pandas as pd


def to_dataframe(records: Iterable[Dict[str, str]]) -> pd.DataFrame:
    """Convert list of dicts into a DataFrame with stable column order."""

    df = pd.DataFrame(records)
    if df.empty:
        return df

    preferred = ["title", "price", "rating", "url", "source"]
    ordered = [col for col in preferred if col in df.columns] + [
        col for col in df.columns if col not in preferred
    ]
    return df[ordered]
