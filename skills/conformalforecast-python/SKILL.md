---
name: conformalforecast-python
description: conformalforecast, Nixtla's Python package for conformal intervals on forecasts. Use when a point forecaster needs calibrated or self-updating prediction intervals. The R package conformalForecast is separate.
license: CC0-1.0
metadata:
  package: pypi:conformalforecast
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Wrap a fitted StatsForecast, MLForecast or NeuralForecast object, or any callable, in an adapter, then calibrate a method on its cross-validation errors. `SplitConformal` is the baseline. `AdaptiveConformalInference` and `NonexchangeableConformalPrediction` suit drifting series and recalibrate through `update`.

`calibrate_cv` returns a new fitted object and leaves the method unchanged. `predict` takes a `(series, time)` array and returns `point` shaped `(series, 1, horizon)` and `interval` with a last axis of lower and upper. Call `update` with `prediction.point`; passing the whole prediction object raises a `TypeError`. `alpha=0.1` means 90% intervals. The core install has no forecasting library, so add the `nixtla` extra. The project calls itself alpha and may change without deprecations before 0.2.0.

```python
# pip install "conformalforecast[nixtla]"
import numpy as np, pandas as pd
from statsforecast import StatsForecast
from statsforecast.models import SeasonalNaive
from conformalforecast import SplitConformal
from conformalforecast.adapters import StatsForecastAdapter

df = pd.DataFrame({"unique_id": "a", "ds": pd.date_range("2000-01-01", periods=132, freq="MS"),
                   "y": np.random.randn(132)})
sf = StatsForecast(models=[SeasonalNaive(season_length=12)], freq="MS").fit(df=df)
fc = StatsForecastAdapter(sf=sf, train_df=df, horizon=6, freq="MS", model_name="SeasonalNaive")
fitted = SplitConformal(alpha=0.1).calibrate_cv(fc, n_windows=30, refit=True)
pred = fitted.predict(df["y"].to_numpy()[None, :])   # pred.point, pred.interval
```

Docs: https://nixtlaverse.nixtla.io/conformalforecast/
