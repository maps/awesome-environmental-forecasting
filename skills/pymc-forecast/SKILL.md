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

Since 0.3.0 the model signature is `model(self, covariates, data=None)`, and `time_series` became `innovations`, which takes an unregistered `pm.Normal.dist(...)`. `Forecaster` fits by ADVI and warns when the loss is still falling. Without a warning the spread can still be wrong: on the model below ADVI gave a one-step standard deviation of about 3, against 0.8 from NUTS. Use `HMCForecaster` for NUTS when you need the intervals. `forecast()` returns an xarray `DataTree` of draws with dims `(chain, draw, time_future)`. `StatespaceForecaster` and `PathfinderForecaster` need `pip install "pymc-forecast[extras]"`.

```python
import numpy as np, pandas as pd, pymc as pm, pytensor.tensor as pt
from pymc_forecast import HMCForecaster, ForecastingModel
dates = pd.date_range("2024-01-07", periods=60, freq="W")
y = pd.Series(np.cumsum(np.random.default_rng(0).normal(0.2, 1, 60)) + 10, index=dates)
class LocalLevel(ForecastingModel):
    def model(self, covariates, data=None):
        drift = self.innovations("drift", pm.Normal.dist(0.0, 0.5))
        sigma = pm.HalfNormal("sigma", 1.0)
        start = pm.Normal("start", 10.0, 5.0)       # without it the level starts at zero
        self.predict(pm.Normal.dist(0.0, sigma), start + pt.cumsum(drift))
fc = HMCForecaster(LocalLevel(), y, random_seed=0,
                   sample_kwargs={"cores": 1, "target_accept": 0.99})
draws = fc.forecast(horizon=8, num_samples=500)["predictions"]["forecast"]
```

Docs: https://pymc-labs.github.io/pymc-forecast/
