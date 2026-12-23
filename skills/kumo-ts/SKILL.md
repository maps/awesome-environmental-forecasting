---
name: kumo-ts
description: Kumo-TS (formerly NV-Tesseract), NVIDIA's pretrained models for time series. Use when forecasting several channels with retrieval from history, or finding anomalies in multivariate sensor data.
license: CC0-1.0
metadata:
  package: github:NVIDIA/Kumo-TS
  version: "1.0.1"
  checked: "2026-12-23"
  example: read
---

The repository root is not installable, so `pip install git+...` on it fails. Clone it and install the package you need, `Kumo-Forecast` or `Kumo-Anomaly`. Keep them in separate environments, because both expose a top-level module called `sdk`.

The dataframe needs `timestamp` and `target` columns. `perform_forecasting` returns point forecasts in a `target_forecast` column, with no quantiles. Gaps are filled with zeros unless you set `handle_missingness=True`, which loads a different checkpoint. Passing `context_df` adds nearest-neighbour retrieval from older history. Each forecasting checkpoint is about 1.4 GB, and checkpoints load through pickle, so open only files you trust.

```python
# git clone https://github.com/NVIDIA/Kumo-TS && pip install -e Kumo-TS/Kumo-Forecast
import numpy as np, pandas as pd
from sdk.forecasting import ForecastingConfig, perform_forecasting

df = pd.DataFrame({"timestamp": pd.date_range("2023-01-01", periods=600, freq="h"),
                   "target": np.sin(np.linspace(0, 12, 600))})
fc = perform_forecasting(df=df, config=ForecastingConfig(seq_len=512, forecast_horizon=72))
```

For anomalies, install `Kumo-Anomaly` (Python 3.12) and call `perform_anomaly_analysis_with_diffusion` from `sdk.anomaly_analysis`.

Docs: https://github.com/NVIDIA/Kumo-TS/blob/main/Kumo-Forecast/README.md
