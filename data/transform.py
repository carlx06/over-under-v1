from __future__ import annotations
import pandas as pd
from core.analysis import analyze_match
from core.decision import calculate_edge, implied_probability, classify_edge
from core.metrics import to_percent

def build_analysis_table(games_df: pd.DataFrame, odds_df: pd.DataFrame, team_stats: dict) -> pd.DataFrame:
    merged = games_df.merge(odds_df, on=["home_team", "away_team"], how="left")
    rows: list[dict] = []

    for _, row in merged.iterrows():
        home = team_stats[row["home_team"]]
        away = team_stats[row["away_team"]]
        analysis = analyze_match(home, away)

        over_edge = calculate_edge(analysis.prob_over_25, row["over_25_odds"])
        under_edge = calculate_edge(analysis.prob_under_25, row["under_25_odds"])

        rows.append({
            "date": row["date"],
            "league": row["league"],
            "match": f'{row["home_team"]} x {row["away_team"]}',
            "expected_home_goals": round(analysis.expected_home_goals, 2),
            "expected_away_goals": round(analysis.expected_away_goals, 2),
            "expected_total_goals": round(analysis.expected_total_goals, 2),
            "prob_over_25": analysis.prob_over_25,
            "prob_under_25": analysis.prob_under_25,
            "prob_over_25_pct": to_percent(analysis.prob_over_25),
            "prob_under_25_pct": to_percent(analysis.prob_under_25),
            "over_25_odds": row["over_25_odds"],
            "under_25_odds": row["under_25_odds"],
            "over_25_implied": implied_probability(row["over_25_odds"]),
            "under_25_implied": implied_probability(row["under_25_odds"]),
            "over_25_implied_pct": to_percent(implied_probability(row["over_25_odds"])),
            "under_25_implied_pct": to_percent(implied_probability(row["under_25_odds"])),
            "over_25_edge": over_edge,
            "under_25_edge": under_edge,
            "over_25_edge_pct": to_percent(over_edge),
            "under_25_edge_pct": to_percent(under_edge),
            "over_25_recommendation": classify_edge(over_edge),
            "under_25_recommendation": classify_edge(under_edge),
        })

    return pd.DataFrame(rows)
