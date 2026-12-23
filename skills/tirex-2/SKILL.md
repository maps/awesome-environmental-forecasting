---
name: tirex-2
description: TiRex-2, NXAI's 82M-parameter zero-shot forecaster for one or many targets. Use when forecasting with past and known-future covariates under an Apache-2.0 licence, or when TiRex-2 fails to compile on a CPU.
license: CC0-1.0
metadata:
  package: pypi:tirex-2
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Import `tirex2`; the older `tirex` package is a different, univariate model. `load_model` defaults to `device="cuda"`, so pass `device="cpu"` elsewhere. Forecasts are shaped `(targets, 9 quantiles, horizon)`, with the quantile axis in the middle. Future covariates span context plus horizon.

On a CPU the first forecast compiles C++ through `torch.compile` and needs `g++` and the Python headers. If it stops with `Python.h: No such file`, set `TORCHDYNAMO_DISABLE=1` before starting Python. `model.forecast_df` accepts dataframes. Incremental streaming belongs to the separate TiRex-2 PRO; the open release recomputes over the whole context on each call.

```python
# pip install tirex-2
import torch
from tirex2 import TimeseriesType, load_model

model = load_model("NX-AI/TiRex-2", device="cpu")
flow = torch.sin(torch.arange(256).float() / 8).unsqueeze(0)   # (targets, time)
ts = TimeseriesType(target=flow, past_covariates=None, future_covariates=torch.rand(1, 256 + 32))
fc = model.forecast([ts], prediction_length=32, output_type="numpy")[0]   # (1, 9, 32)
```

The project ships a fuller skill: https://github.com/NX-AI/tirex-2/blob/main/plugins/tirex2/skills/tirex2-forecasting/SKILL.md

Docs: https://nx-ai.github.io/tirex-2/
