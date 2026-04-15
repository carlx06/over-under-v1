from dataclasses import dataclass

@dataclass(frozen=True)
class AppSettings:
    recent_matches_weight: float = 0.35
    season_weight: float = 0.65
    home_advantage_goals: float = 0.15
    min_edge_for_bet: float = 0.04   # 4%
    strong_edge_threshold: float = 0.08  # 8%
    lines_to_show: tuple = (1.5, 2.5, 3.5)

SETTINGS = AppSettings()
