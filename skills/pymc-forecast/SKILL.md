---
name: pymc-forecast
description: pymc-forecast, forecasting on top of PyMC models. Use when you write your own Bayesian time-series model and want the train and forecast split, rolling backtests and CRPS handled for you.
license: CC0-1.0
metadata:
  package: pypi:pymc-forecast
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

You write the generative model once, call `predict()` once, and the package adds the matching `_future` variables for the horizon. Prefer it to hand-built `set_data` forecasting when latent states run through time.

Since 0.3.0 the model signature is `model(self, covariates, data=None)`, and `time_series` became `innovations`, which takes an unregistered `pm.Normal.dist(...)`. `Forecaster` fits by ADVI, warns when it has not converged, and can be confidently wrong then; swap in `HMCForecaster` for NUTS. `forecast()` returns an xarray `DataTree` of draws with dims `(chain, draw, time_future)`. `StatespaceForecaster` and `PathfinderForecaster` need `pip install "pymc-forecast[extras]"`.

```python
import numpy as np, pandas as pd, pymc as pm, pytensor.tensor as pt
from pymc_forecast import Forecaster, ForecastingModel
dates = pd.date_range("2024-01-07", periods=60, freq="W")
y = pd.Series(np.cumsum(np.random.default_rng(0).normal(0.2, 1, 60)) + 10, index=dates)
class LocalLevel(ForecastingModel):
    def model(self, covariates, data=None):
        drift = self.innovations("drift", pm.Normal.dist(0.0, 0.5))
        sigma = pm.HalfNormal("sigma", 1.0)
        self.predict(pm.Normal.dist(0.0, sigma), pt.cumsum(drift))
fc = Forecaster(LocalLevel(), y, num_steps=5_000, random_seed=0)
draws = fc.forecast(horizon=8, num_samples=500)["predictions"]["forecast"]
```

Docs: https://pymc-labs.github.io/pymc-forecast/
