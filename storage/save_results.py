from __future__ import annotations
import pandas as pd
from pathlib import Path

RESULTS_FILE = Path("runtime/results_history.csv")
RESULTS_FILE.parent.mkdir(exist_ok=True)

def save_results(df: pd.DataFrame) -> Path:
    df.to_csv(RESULTS_FILE, index=False)
    return RESULTS_FILE
