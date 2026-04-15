from __future__ import annotations
import pandas as pd

def get_mock_odds() -> pd.DataFrame:
    return pd.DataFrame([
        {"home_team": "Arsenal", "away_team": "Brighton", "over_25_odds": 1.92, "under_25_odds": 1.92},
        {"home_team": "Real Sociedad", "away_team": "Villarreal", "over_25_odds": 2.08, "under_25_odds": 1.78},
        {"home_team": "Atalanta", "away_team": "Torino", "over_25_odds": 2.00, "under_25_odds": 1.84},
    ])
