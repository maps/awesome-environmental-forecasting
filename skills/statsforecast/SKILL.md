---
name: statsforecast
description: StatsForecast, Nixtla's fast ARIMA, ETS, Theta and related models. Use when forecasting many series with statistical models, or when old code imports Numba settings or the environment has pandas 3.
license: CC0-1.0
metadata:
  package: pypi:statsforecast
  version: "2.1.1"
  checked: "2026-12-23"
  example: ran
---

The models run in compiled C++ since 2.1.0, and Numba is no longer a dependency, so drop any `NUMBA_*` or `NIXTLA_NUMBA_*` settings and warm-up runs. The package pins `pandas<3`, so it cannot share an environment with code that needs pandas 3.

New in 2.1.0: `UCM`, an unobserved-components model; `StatsForecast.simulate` for sample paths, which works for ARIMA and ETS but fails with `UCM`; and a `distribution` argument on `AutoARIMA` and `AutoETS` for non-normal errors. `StatsForecast(...)` takes no `df`; give the data to `forecast`, `fit` or `cross_validation`. Column names for `UCM` come from its settings unless you pass `alias`.

```python
# pip install statsforecast
import numpy as np, pandas as pd
from statsforecast import StatsForecast
from statsforecast.models import UCM, AutoETS

df = pd.DataFrame({"unique_id": "a", "ds": pd.date_range("2015-01-01", periods=120, freq="MS"),
                   "y": 10 + 3 * np.sin(np.arange(120) / 12 * 6.283) + np.random.randn(120) * 0.3})
sf = StatsForecast(models=[AutoETS(season_length=12), UCM(level="local level", seasonal=12, alias="UCM")],
                   freq="MS")
fc = sf.forecast(df=df, h=12, level=[90])
```

Docs: https://nixtlaverse.nixtla.io/statsforecast/
