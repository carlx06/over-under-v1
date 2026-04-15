from __future__ import annotations
from config.constants import (
    RECOMMENDATION_SKIP,
    RECOMMENDATION_STRONG,
    RECOMMENDATION_WEAK,
)
from config.settings import SETTINGS

def implied_probability(odds: float) -> float:
    if odds <= 0:
        raise ValueError("A odd deve ser maior que zero.")
    return 1 / odds

def calculate_edge(model_probability: float, odds: float) -> float:
    return model_probability - implied_probability(odds)

def classify_edge(edge: float) -> str:
    if edge >= SETTINGS.strong_edge_threshold:
        return RECOMMENDATION_STRONG
    if edge >= SETTINGS.min_edge_for_bet:
        return RECOMMENDATION_WEAK
    return RECOMMENDATION_SKIP
