from __future__ import annotations
import math
from core.models import TeamStats, MatchAnalysis
from config.settings import SETTINGS

def poisson_pmf(k: int, lam: float) -> float:
    return math.exp(-lam) * (lam ** k) / math.factorial(k)

def probability_total_goals_over(line: float, expected_total_goals: float, max_goals: int = 10) -> float:
    threshold = math.floor(line) + 1
    prob_under_or_equal = sum(poisson_pmf(k, expected_total_goals) for k in range(threshold))
    return max(0.0, min(1.0, 1 - prob_under_or_equal))

def estimate_expected_goals(home: TeamStats, away: TeamStats) -> tuple[float, float, float]:
    home_attack = (
        SETTINGS.season_weight * home.avg_goals_scored_home
        + SETTINGS.recent_matches_weight * home.recent_avg_scored
    )
    away_defense = (
        SETTINGS.season_weight * away.avg_goals_conceded_away
        + SETTINGS.recent_matches_weight * away.recent_avg_conceded
    )
    away_attack = (
        SETTINGS.season_weight * away.avg_goals_scored_away
        + SETTINGS.recent_matches_weight * away.recent_avg_scored
    )
    home_defense = (
        SETTINGS.season_weight * home.avg_goals_conceded_home
        + SETTINGS.recent_matches_weight * home.recent_avg_conceded
    )

    expected_home_goals = ((home_attack + away_defense) / 2) + SETTINGS.home_advantage_goals
    expected_away_goals = ((away_attack + home_defense) / 2)

    expected_home_goals = max(0.2, expected_home_goals)
    expected_away_goals = max(0.2, expected_away_goals)
    expected_total_goals = expected_home_goals + expected_away_goals
    return expected_home_goals, expected_away_goals, expected_total_goals

def analyze_match(home: TeamStats, away: TeamStats) -> MatchAnalysis:
    expected_home_goals, expected_away_goals, expected_total_goals = estimate_expected_goals(home, away)

    prob_over_15 = probability_total_goals_over(1.5, expected_total_goals)
    prob_over_25 = probability_total_goals_over(2.5, expected_total_goals)
    prob_over_35 = probability_total_goals_over(3.5, expected_total_goals)

    return MatchAnalysis(
        expected_home_goals=expected_home_goals,
        expected_away_goals=expected_away_goals,
        expected_total_goals=expected_total_goals,
        prob_over_15=prob_over_15,
        prob_over_25=prob_over_25,
        prob_over_35=prob_over_35,
        prob_under_25=1 - prob_over_25,
        prob_under_35=1 - prob_over_35,
    )
