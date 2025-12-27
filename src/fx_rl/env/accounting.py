from __future__ import annotations

from dataclasses import dataclass


@dataclass
class AccountState:
    """
    Minimal accounting for unit positions {-1, 0, +1}.

    - position: -1 short, 0 flat, +1 long
    - entry_price: fill price at which current position was opened (None if flat)
    - realized_pnl: cumulative realized pnl (in price units, not pips)
    """

    position: int = 0
    entry_price: float | None = None
    realized_pnl: float = 0.0

    def mark_to_mid(self, bid: float, ask: float) -> float:
        """Unrealized PnL marked to mid."""
        if self.position == 0 or self.entry_price is None:
            return 0.0
        mid = (bid + ask) / 2.0
        if self.position > 0:
            return mid - self.entry_price
        return self.entry_price - mid

    def equity(self, bid: float, ask: float) -> float:
        return self.realized_pnl + self.mark_to_mid(bid, ask)

    def _close_if_needed(self, bid: float, ask: float) -> None:
        if self.position == 0 or self.entry_price is None:
            self.position = 0
            self.entry_price = None
            return

        if self.position > 0:
            # close long at bid
            self.realized_pnl += bid - self.entry_price
        else:
            # close short at ask
            self.realized_pnl += self.entry_price - ask
        self.position = 0
        self.entry_price = None

    def set_target_position(self, target_position: int, bid: float, ask: float) -> None:
        """
        Change position to target_position at current bid/ask.

        - If target equals current, no-op.
        - If switching sides (long<->short), we close then open.
        """
        if target_position not in (-1, 0, 1):
            raise ValueError("target_position must be one of {-1, 0, +1}")

        if target_position == self.position:
            return

        # If we need to leave current position, realize it first.
        self._close_if_needed(bid=bid, ask=ask)

        # Then open target if non-flat.
        if target_position == 0:
            return
        if target_position > 0:
            self.position = 1
            self.entry_price = ask  # enter long at ask
        else:
            self.position = -1
            self.entry_price = bid  # enter short at bid
