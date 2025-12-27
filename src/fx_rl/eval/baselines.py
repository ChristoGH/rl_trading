from __future__ import annotations

import argparse

from fx_rl.data.load_ticks import load_ticks_csv
from fx_rl.env.trading_env import TradingEnv, TradingEnvConfig


def run_random_policy(env: TradingEnv, steps: int = 200) -> float:
    obs, _ = env.reset()
    _ = obs
    total = 0.0
    for _ in range(steps):
        a = env.action_space.sample()
        _, r, terminated, truncated, _ = env.step(a)
        total += float(r)
        if terminated or truncated:
            break
    return total


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser()
    p.add_argument(
        "--ticks-csv",
        type=str,
        required=True,
        help="Path to a small ticks CSV (timestamp,bid,ask).",
    )
    args = p.parse_args(argv)

    ticks = load_ticks_csv(args.ticks_csv)
    env = TradingEnv(ticks=ticks, config=TradingEnvConfig())
    total = run_random_policy(env)
    print(f"random_policy_total_reward={total:.6f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
