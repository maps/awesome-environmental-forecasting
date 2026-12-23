---
name: timestral
description: Timestral, Mistral AI's zero-shot forecaster for one or many series with covariates. Use when forecasting without training, on a CPU, or with drivers known over the horizon such as weather forecasts.
license: CC0-1.0
metadata:
  package: github:mistralai/timestral
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

The package is not on PyPI, so install it from GitHub. Checkpoints are `mistralai/Timestral-5M`, `-28M`, `-123M` and `-209M`, and the 5M one is a 21 MB download that runs well on a CPU. Context is `(series, variates, time)` with NaN for missing values; the variates of a series are forecast jointly. Known covariates must span context plus horizon. Quantiles come back as torch tensors with the level on the last axis: `(series, variates, horizon, 21)`.

```python
# pip install git+https://github.com/mistralai/timestral.git
import numpy as np
from timestral import TimestralForecaster

model = TimestralForecaster.from_pretrained("mistralai/Timestral-5M")
flow = np.random.randn(2, 1, 500).cumsum(-1)
rain = np.random.rand(2, 1, 500 + 24)
fc = model.forecast(flow, prediction_length=24, known_covariates=rain)
fc.median, fc.quantile(0.9)   # each (2, 1, 24)
```

The code is Apache-2.0. The weights use a modified MIT licence that grants no rights to anyone whose company, or employer, earned over $20 million in the preceding month.

Docs: https://github.com/mistralai/timestral
