from __future__ import annotations
import pandas as pd

def get_mock_games() -> pd.DataFrame:
    return pd.DataFrame([
        {"date": "2026-04-16", "league": "Premier League", "home_team": "Arsenal", "away_team": "Brighton"},
        {"date": "2026-04-16", "league": "La Liga", "home_team": "Real Sociedad", "away_team": "Villarreal"},
        {"date": "2026-04-16", "league": "Serie A", "home_team": "Atalanta", "away_team": "Torino"},
    ])
