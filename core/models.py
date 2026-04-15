from dataclasses import dataclass

@dataclass
class TeamStats:
    team: str
    avg_goals_scored: float
    avg_goals_conceded: float
    avg_goals_scored_home: float
    avg_goals_conceded_home: float
    avg_goals_scored_away: float
    avg_goals_conceded_away: float
    recent_avg_scored: float
    recent_avg_conceded: float

@dataclass
class MatchInput:
    date: str
    league: str
    home_team: str
    away_team: str
    over_25_odds: float
    under_25_odds: float

@dataclass
class MatchAnalysis:
    expected_home_goals: float
    expected_away_goals: float
    expected_total_goals: float
    prob_over_15: float
    prob_over_25: float
    prob_over_35: float
    prob_under_25: float
    prob_under_35: float
