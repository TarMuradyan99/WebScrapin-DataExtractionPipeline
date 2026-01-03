from __future__ import annotations

from pathlib import Path

import pandas as pd


def export_csv(df: pd.DataFrame, path: Path) -> None:
    df.to_csv(path, index=False)
