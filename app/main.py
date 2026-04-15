from __future__ import annotations
import sys
from pathlib import Path

import streamlit as st
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.append(str(ROOT_DIR))

from data.fetch_games import get_mock_games
from data.fetch_odds import get_mock_odds
from data.fetch_stats import get_mock_team_stats
from data.transform import build_analysis_table
from storage.save_predictions import save_predictions
from storage.database import read_dataframe

st.set_page_config(page_title="Over/Under Dashboard", layout="wide")

st.title("Over/Under Dashboard — V1")
st.caption("Versão inicial com dados simulados, arquitetura pronta para APIs reais.")

games_df = get_mock_games()
odds_df = get_mock_odds()
team_stats = get_mock_team_stats()
analysis_df = build_analysis_table(games_df, odds_df, team_stats)

tab1, tab2 = st.tabs(["Análises do dia", "Histórico salvo"])

with tab1:
    st.subheader("Partidas do dia")
    st.dataframe(
        analysis_df[[
            "date", "league", "match", "expected_total_goals",
            "prob_over_25_pct", "over_25_odds", "over_25_edge_pct", "over_25_recommendation",
            "prob_under_25_pct", "under_25_odds", "under_25_edge_pct", "under_25_recommendation",
        ]],
        use_container_width=True,
        hide_index=True,
    )

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Jogos analisados", len(analysis_df))
    with col2:
        strong_count = (
            (analysis_df["over_25_recommendation"] == "Valor forte").sum()
            + (analysis_df["under_25_recommendation"] == "Valor forte").sum()
        )
        st.metric("Entradas fortes", int(strong_count))
    with col3:
        avg_goals = analysis_df["expected_total_goals"].mean()
        st.metric("Média de gols esperados", f"{avg_goals:.2f}")

    if st.button("Salvar snapshot no histórico"):
        path = save_predictions(analysis_df)
        st.success(f"Snapshot salvo em: {path}")

with tab2:
    st.subheader("Histórico")
    history_df = read_dataframe()
    if history_df.empty:
        st.info("Ainda não há histórico salvo.")
    else:
        st.dataframe(history_df, use_container_width=True, hide_index=True)
