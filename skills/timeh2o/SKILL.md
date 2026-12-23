---
name: timeh2o
description: TimeH2O, H2O.ai's zero-shot forecaster with known-future covariates. Use when evaluating TimeH2O for research, or when loading it fails because the weights are gated on Hugging Face.
license: CC0-1.0
metadata:
  package: pypi:h2ofm
  version: "0.43.1"
  checked: "2026-12-23"
  example: read
---

Install `h2ofm` (Python 3.12 or later). The weights are non-commercial and gated: the user must accept the conditions on the Hugging Face model page, then you load with their token in `HF_TOKEN` or `token=`.

`h2oai/timeh2o-v1` has 108M parameters and uses known-future covariates; the released checkpoints ignore `past_covariates`. `timeh2o-v1-tiny` has 5.8M and ignores all covariates. A 2-D context in `forecast` is `(targets, time)`, and each target is forecast from its own history, so related series do not inform each other. Use `forecast_many` for series of different lengths. `future_covariates` span history plus horizon. Quantiles are on the last axis, `(horizon, 9)`. In `forecast_df`, pass a dataframe as `horizon` to supply future covariates.

```python
# pip install h2ofm
import numpy as np
from h2ofm import TimeH2O

model = TimeH2O.from_pretrained("h2oai/timeh2o-v1")
flow = np.sin(np.arange(200) / 10)
rain = np.random.rand(200 + 24)
fc = model.forecast(flow, horizon=24, future_covariates=rain)
fc.point, fc.quantile(0.9)   # each (24,)
```

Docs: https://pypi.org/project/h2ofm/
