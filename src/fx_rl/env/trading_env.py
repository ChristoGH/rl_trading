from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import gymnasium as gym
import numpy as np
import pandas as pd

from fx_rl.env.accounting import AccountState
from fx_rl.state.context_vector import build_context_vector
from fx_rl.state.tick_image import TickImageConfig, build_tick_image


@dataclass(frozen=True)
class TradingEnvConfig:
    decision_interval_minutes: int = 15
    lookback_seconds: int = 7200
    max_episode_steps: int | None = None
    pip_size: float = 1e-4
    tick_image: TickImageConfig = TickImageConfig()


class TradingEnv(gym.Env):
    """
    Minimal FX tick-based RL env:

    - Discrete action space: {0: hold, 1: long, 2: short}
    - Uses bid/ask fills (spread paid implicitly on entry/exit)
    - Observation = {"image": tick-image, "context": vector}
    """

    metadata = {"render_modes": []}

    def __init__(self, ticks: pd.DataFrame, config: TradingEnvConfig | None = None):
        super().__init__()
        self.config = config or TradingEnvConfig()
        self._ticks = self._standardize_ticks(ticks)

        self._decision_times = self._make_decision_times(
            self._ticks["timestamp"].iloc[0], self._ticks["timestamp"].iloc[-1]
        )
        if len(self._decision_times) < 2:
            raise ValueError("Not enough decision times given tick range.")

        # spaces
        img_h = self.config.tick_image.time_bins
        img_w = self.config.tick_image.price_bins
        self.observation_space = gym.spaces.Dict(
            {
                "image": gym.spaces.Box(low=0.0, high=1.0, shape=(img_h, img_w), dtype=np.float32),
                "context": gym.spaces.Box(low=-np.inf, high=np.inf, shape=(4,), dtype=np.float32),
            }
        )
        self.action_space = gym.spaces.Discrete(3)

        # state
        self._t_idx = 0
        self._account = AccountState()
        self._last_equity = 0.0
        self._steps = 0

    @staticmethod
    def _standardize_ticks(ticks: pd.DataFrame) -> pd.DataFrame:
        required = {"timestamp", "bid", "ask"}
        missing = required - set(ticks.columns)
        if missing:
            raise ValueError(f"ticks is missing required columns: {sorted(missing)}")

        df = ticks.copy()
        df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
        df = df.sort_values("timestamp").reset_index(drop=True)
        df["bid"] = df["bid"].astype(float)
        df["ask"] = df["ask"].astype(float)
        return df

    def _make_decision_times(
        self, start_ts: pd.Timestamp, end_ts: pd.Timestamp
    ) -> pd.DatetimeIndex:
        # Align to the next interval boundary for the first decision time.
        start = start_ts.ceil(f"{self.config.decision_interval_minutes}min")
        end = end_ts.floor(f"{self.config.decision_interval_minutes}min")
        return pd.date_range(
            start=start, end=end, freq=f"{self.config.decision_interval_minutes}min", tz="UTC"
        )

    def _last_tick_before(self, t: pd.Timestamp) -> tuple[float, float]:
        idx = self._ticks["timestamp"].searchsorted(t, side="right") - 1
        if idx < 0:
            raise ValueError(f"No tick exists before decision time {t}.")
        row = self._ticks.iloc[int(idx)]
        return float(row["bid"]), float(row["ask"])

    def _obs_at(self, t: pd.Timestamp) -> dict[str, Any]:
        image = build_tick_image(
            ticks=self._ticks,
            end_ts=t,
            cfg=self.config.tick_image,
        )
        bid, ask = self._last_tick_before(t)
        context = build_context_vector(
            decision_ts=t,
            position=self._account.position,
            bid=bid,
            ask=ask,
            pip_size=self.config.pip_size,
        )
        return {"image": image, "context": context}

    def reset(self, *, seed: int | None = None, options: dict[str, Any] | None = None):
        super().reset(seed=seed)
        self._t_idx = 0
        self._steps = 0
        self._account = AccountState()

        t0 = self._decision_times[self._t_idx]
        bid, ask = self._last_tick_before(t0)
        self._last_equity = self._account.equity(bid, ask)
        return self._obs_at(t0), {}

    def step(self, action: int):
        if not self.action_space.contains(action):
            raise ValueError("Invalid action.")

        if self._t_idx >= len(self._decision_times) - 1:
            raise RuntimeError("Episode is done; call reset().")

        t = self._decision_times[self._t_idx]
        bid, ask = self._last_tick_before(t)

        target_pos = {0: self._account.position, 1: 1, 2: -1}[int(action)]
        self._account.set_target_position(target_pos, bid=bid, ask=ask)

        # advance time
        self._t_idx += 1
        self._steps += 1
        t_next = self._decision_times[self._t_idx]
        bid_next, ask_next = self._last_tick_before(t_next)

        equity_next = self._account.equity(bid_next, ask_next)
        reward = float(equity_next - self._last_equity)
        self._last_equity = equity_next

        terminated = False
        truncated = False
        if self._t_idx >= len(self._decision_times) - 1:
            terminated = True
        if (
            self.config.max_episode_steps is not None
            and self._steps >= self.config.max_episode_steps
        ):
            truncated = True

        obs = self._obs_at(t_next)
        info = {"time": t_next, "equity": equity_next, "position": self._account.position}
        return obs, reward, terminated, truncated, info
