# Metrics

Core metrics for RL trading evaluation:

- **Total return / PnL**
- **Max drawdown**
- **Sharpe / Sortino** (on decision-interval returns)
- **Turnover / churn** (position changes per day)
- **Hit rate** (win%)
- **Average win / average loss**
- **Expectancy**: \(p(win)\cdot avg(win) - p(loss)\cdot avg(loss)\)
- **Average spread paid** (pips)

Walk-forward reporting should include per-fold metrics and distribution summaries.
