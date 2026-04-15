from __future__ import annotations
import pandas as pd
from storage.database import append_dataframe

def save_predictions(df: pd.DataFrame):
    columns = [
        "date",
        "league",
        "match",
        "expected_total_goals",
        "prob_over_25_pct",
        "prob_under_25_pct",
        "over_25_odds",
        "under_25_odds",
        "over_25_edge_pct",
        "under_25_edge_pct",
        "over_25_recommendation",
        "under_25_recommendation",
    ]
    return append_dataframe(df[columns].copy())
