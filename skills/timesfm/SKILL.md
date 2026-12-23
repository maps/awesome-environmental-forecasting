---
name: timesfm
description: TimesFM, Google's pretrained forecaster. Use when running TimesFM 3.0 with covariates or several targets, choosing a checkpoint you may use commercially, or updating TimesFmHparams code.
license: CC0-1.0
metadata:
  package: pypi:timesfm
  version: "3.0.2"
  checked: "2026-12-23"
  example: read
---

TimesFM 3.0 is imported from `timesfm3`, a second module inside the `timesfm` package; the 2.5 code stays in `timesfm`, and 1.0 or 2.0 checkpoints need `timesfm==1.3.0`. Install the `torch` extra, because plain `timesfm` brings no backend and the 3.0 classes are missing without it.

The 3.0 weights (1.3 GB) are restricted to non-commercial, non-production use. For commercial work use the Apache-2.0 2.5 weights, or 3.0 through BigQuery ML. Targets are `(variates, time)`; past-and-future covariates span context plus horizon. `TimesFM3Evaluator` has benchmark defaults that clip forecasts at zero when the history is non-negative, while `TimesFM3Forecaster` leaves them alone. With more than 32 targets and covariates together, the evaluator splits the targets into groups and, if the covariates alone pass 31, drops some at random without a warning. Only the last 15,360 steps of history are used.

```python
# pip install "timesfm[torch]"
import numpy as np
from timesfm3 import TimesFM3Forecaster

model = TimesFM3Forecaster.from_pretrained("google/timesfm-3.0-pytorch", device="cpu")
flow = np.random.rand(1, 256).astype(np.float32)
rain = np.random.rand(1, 256 + 32).astype(np.float32)
out = model.predict(flow, horizon=32, past_future_covariates=rain, return_quantiles=True)
out.forecast, out.quantiles   # (1, 32), (1, 32, 9)
```

The project ships a fuller skill: https://github.com/google-research/timesfm/blob/master/timesfm-forecasting/SKILL.md

Docs: https://github.com/google-research/timesfm
