---
name: ts-icl
description: TS-ICL, EDF's in-context model for time series. Use when filling gaps in a sensor record, forecasting from a history with missing values, or classifying series without training, for non-commercial work.
license: CC0-1.0
metadata:
  package: pypi:tsicl
  version: "0.3.1"
  checked: "2026-12-23"
  example: ran
---

One checkpoint does zero-shot forecasting, gap filling and classification. Install `tsicl` (Python 3.12 or later); `TSICL()` downloads `tsicl-v2.ckpt`, 354 MB, from Hugging Face. Mark missing values as NaN and leave them in place.

`forecast` and `impute` each return a pair of torch tensors, the point estimate and the quantiles. Since 0.3.1 the point is the median; pass `point_estimator="mean"` for the 0.3.0 behaviour. `impute` re-estimates the whole series, observed points included; `replace_by_gt=True` keeps the values you measured and fills only the gaps. Quantile levels must be hundredths between 0.01 and 0.99. Arrays with several channels are `(batch, time, variates)`, time before variates. Covariates go in `covars`, with length context plus horizon when the future is known.

```python
# pip install tsicl
import numpy as np
from tsicl import TSICL

model = TSICL()
level = np.sin(np.arange(400) / 12)
level[50:60] = np.nan
point, q = model.forecast(inputs=level, prediction_length=48, quantile_levels=[0.1, 0.5, 0.9])
filled, q = model.impute(inputs=level, quantile_levels=[0.1, 0.5, 0.9], replace_by_gt=True)
```

Code and weights are both limited to research, testing and evaluation. The licence excludes commercial and production use, including use of the outputs.

Docs: https://github.com/EDF-Lab/ts-icl
