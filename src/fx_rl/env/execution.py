from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Fill:
    price: float


def fill_price_for_target_position(
    current_pos: int, target_pos: int, bid: float, ask: float
) -> float | None:
    """
    Returns the fill price used to ENTER the target position, or None if no trade is needed.

    Conventions:
    - Enter/extend long: buy at ask
    - Enter/extend short: sell at bid
    - Going to flat: handled by close logic elsewhere (uses bid for long close, ask for short close)
    """
    if target_pos == current_pos:
        return None
    if target_pos > current_pos:
        # moving in the buy direction (e.g. -1->0, 0->+1, -1->+1)
        return ask
    # moving in the sell direction (e.g. +1->0, 0->-1, +1->-1)
    return bid


def spread_pips(bid: float, ask: float, pip_size: float = 1e-4) -> float:
    return (ask - bid) / pip_size
