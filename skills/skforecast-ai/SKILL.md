---
name: skforecast-ai
description: skforecast-ai, a rule-based forecasting assistant with an MCP server. Use when you want a validated baseline forecast plus the skforecast script behind it, or forecasting tools for a coding agent.
license: CC0-1.0
metadata:
  package: pypi:skforecast-ai
  version: "0.6.0"
  checked: "2026-12-23"
  example: ran
---

`ForecastingAssistant()` works without an LLM or key: fixed rules choose the forecaster, lags and estimator, so the same data gives the same result. `forecast` returns `predictions`, `metrics` and `code`, the plain skforecast script it ran. With `test_size` it scores on the held-out end of the series; leave that out to forecast the real future. Use `compare` to rank candidates against a seasonal naive baseline.

Only `ask()` needs a model, through the `llm` extra. It requires Python 3.11. Foundation models need the `foundation` extra. `backtest` and `compare` stop with an error before a run of more than 50 estimator fits, or 500 foundation-model windows, unless you pass `confirm_cost=True`.

```python
# pip install skforecast-ai
import numpy as np, pandas as pd
from skforecast_ai import ForecastingAssistant

df = pd.DataFrame({"date": pd.date_range("2015-01-01", periods=120, freq="MS"),
                   "flow": 10 + 3 * np.sin(np.arange(120) / 12 * 6.283)})
result = ForecastingAssistant().forecast(data=df, target="flow", date_column="date",
                                         steps=12, test_size=12)
print(result.metrics, result.code)
```

In Claude Code the MCP server needs `uv` and installs with `/plugin marketplace add skforecast/skforecast-ai`, then `/plugin install skforecast-ai@skforecast-ai`. Its tools include `profile`, `plan`, `create_cv`, `backtest`, `compare` and `forecast`, and they read CSV files.

The project ships a fuller skill: https://github.com/skforecast/skforecast-ai/tree/main/plugin/skills

Docs: https://ai.skforecast.org/stable/
