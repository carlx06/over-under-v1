from __future__ import annotations
from core.models import TeamStats

def get_mock_team_stats() -> dict[str, TeamStats]:
    teams = {
        "Arsenal": TeamStats("Arsenal", 1.95, 0.92, 2.10, 0.80, 1.75, 1.05, 2.00, 0.90),
        "Brighton": TeamStats("Brighton", 1.48, 1.42, 1.65, 1.25, 1.30, 1.58, 1.40, 1.50),
        "Real Sociedad": TeamStats("Real Sociedad", 1.35, 1.10, 1.55, 0.95, 1.12, 1.25, 1.25, 1.20),
        "Villarreal": TeamStats("Villarreal", 1.62, 1.35, 1.75, 1.18, 1.45, 1.52, 1.70, 1.40),
        "Atalanta": TeamStats("Atalanta", 1.88, 1.08, 2.05, 0.92, 1.65, 1.25, 1.95, 1.05),
        "Torino": TeamStats("Torino", 1.10, 1.20, 1.18, 1.05, 1.02, 1.35, 1.00, 1.25),
    }
    return teams
