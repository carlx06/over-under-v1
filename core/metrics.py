from __future__ import annotations

def to_percent(value: float) -> str:
    return f"{value * 100:.2f}%"

def roi(total_profit: float, total_staked: float) -> float:
    if total_staked == 0:
        return 0.0
    return total_profit / total_staked
