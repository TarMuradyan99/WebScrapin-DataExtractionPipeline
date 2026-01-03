from __future__ import annotations

from pathlib import Path

import pandas as pd


def export_excel(df: pd.DataFrame, path: Path) -> None:
    df.to_excel(path, index=False)
