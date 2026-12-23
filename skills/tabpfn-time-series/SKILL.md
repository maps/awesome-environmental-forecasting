---
name: tabpfn-time-series
description: TabPFN-TS, zero-shot forecasting through the TabPFN tabular model. Use when known-future covariates such as weather forecasts or calendars drive the series, or timestamps are irregular.
license: CC0-1.0
metadata:
  package: pypi:tabpfn-time-series
  version: "1.4.0"
  checked: "2026-12-23"
  example: read
---

In 1.4.0 `TabPFNTSPipeline()` runs locally, although the README describes the cloud as the default. Pass `tabpfn_mode=TabPFNMode.CLIENT` to use the Prior Labs API, which sends the data to their servers. Local mode uses TabPFN-3.5, whose weights are non-commercial and need a licence accepted at https://ux.priorlabs.ai plus `TABPFN_TOKEN`; a GPU is advised.

Input columns are `timestamp`, `target`, optional `item_id`, and covariates. Only covariates whose future values you give in `future_df` count; past-only and static columns are dropped. Pass either `future_df` or `prediction_length`. Several targets are forecast independently. Results differ from 1.1 and 1.2, whose local default was the fine-tuned TabPFN-TS-3 checkpoint.

```python
# pip install tabpfn-time-series
import numpy as np, pandas as pd
from tabpfn_time_series import TabPFNMode, TabPFNTSPipeline

df = pd.DataFrame({"timestamp": pd.date_range("2025-01-01", periods=214),
                   "target": np.random.rand(214), "rain": np.random.rand(214)})
pipe = TabPFNTSPipeline(tabpfn_mode=TabPFNMode.LOCAL)
fc = pipe.predict_df(df[:200], future_df=df[200:].drop(columns="target"), quantiles=[0.1, 0.5, 0.9])
```

Docs: https://github.com/PriorLabs/tabpfn-time-series
