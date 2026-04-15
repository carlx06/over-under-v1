from __future__ import annotations
from pathlib import Path
import pandas as pd

RUNTIME_DIR = Path("runtime")
RUNTIME_DIR.mkdir(exist_ok=True)
PREDICTIONS_FILE = RUNTIME_DIR / "predictions_history.csv"

def append_dataframe(df: pd.DataFrame, path: Path = PREDICTIONS_FILE) -> Path:
    if path.exists():
        existing = pd.read_csv(path)
        combined = pd.concat([existing, df], ignore_index=True)
        combined.to_csv(path, index=False)
    else:
        df.to_csv(path, index=False)
    return path

def read_dataframe(path: Path = PREDICTIONS_FILE) -> pd.DataFrame:
    if not path.exists():
        return pd.DataFrame()
    return pd.read_csv(path)
