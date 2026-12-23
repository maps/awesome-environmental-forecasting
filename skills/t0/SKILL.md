---
name: t0
description: T0, The Forecasting Company's open forecasting models. Use when making zero-shot forecasts with known-future covariates in PyTorch or MLX, or fixing T0 code that broke at 0.4 to 0.6.
license: CC0-1.0
metadata:
  package: pypi:tfc-t0
  version: "0.6.1"
  checked: "2026-12-23"
  example: ran
---

Install with a runtime extra, `tfc-t0[torch]` or `tfc-t0[mlx]`; the bare package has neither and cannot forecast. Import `t0`. `t0-gamma` (1 GB) is the newest checkpoint and needs 0.6.0 or later; `t0-alpha` is 400 MB.

The levels argument of `predict` is `quantile_levels`; it was `quantiles` before 0.5.0. Future covariates are `(series, covariates, context + horizon)`. Since 0.6.1 `predict` ignores a covariate that never changes over the context, so an event flag set only in the future has no effect unless you pass `drop_constant_covariates=False`. The settings recommended for `t0-gamma` (`trim_leading_missing`, `symmetric_averaging`, `clip_nonnegative`, `snap_integers`) are off by default in `predict`.

```python
# pip install "tfc-t0[torch]"
import torch
from t0 import T0Forecaster

model = T0Forecaster.from_pretrained("theforecastingcompany/t0-alpha").eval()
flow, rain = torch.randn(4, 512), torch.randn(4, 1, 512 + 64)
out = model.predict(flow, horizon=64, quantile_levels=[0.1, 0.5, 0.9], future_covariates=rain)
out.quantiles   # (4, 64, 3)
```

Docs: https://github.com/theforecastingcompany/tfc-t0
