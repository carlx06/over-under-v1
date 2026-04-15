from __future__ import annotations
from pathlib import Path
import pandas as pd

CACHE_DIR = Path("runtime/cache")
CACHE_DIR.mkdir(parents=True, exist_ok=True)

def save_cache(df: pd.DataFrame, name: str) -> Path:
    path = CACHE_DIR / f"{name}.csv"
    df.to_csv(path, index=False)
    return path

def load_cache(name: str) -> pd.DataFrame | None:
    path = CACHE_DIR / f"{name}.csv"
    if not path.exists():
        return None
    return pd.read_csv(path)
