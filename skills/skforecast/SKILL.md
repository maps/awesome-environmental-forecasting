---
name: skforecast
description: skforecast, forecasting with scikit-learn-compatible models. Use when turning a regressor into a forecaster, backtesting it, running pretrained models beside it, or fixing code that passes regressor=.
license: CC0-1.0
metadata:
  package: pypi:skforecast
  version: "0.28.0"
  checked: "2026-12-23"
  example: ran
---

Pass the model as `estimator=`; `regressor=` was removed in 0.22.0. Backtesting takes a fold object, `TimeSeriesFold`, in `cv`, and returns the metrics and the predictions.

Version 0.28 needs Python 3.11, numpy 2 and pandas 2.3 or 3. Import `save_forecaster` and `load_forecaster` from `skforecast.utils`. After `set_lags`, call `fit` again before predicting. `Arima` comes with the `stats` extra, and its automatic seasonal selection needs `order=None`, `seasonal_order=None` and `m`. Forecasters with categorical features saved by an older version should be refitted. Pretrained models run through `ForecasterFoundation(estimator=FoundationModel("amazon/chronos-3-small"))` from `skforecast.foundation`, and each one needs its own library installed, here `chronos-forecasting>=3.0`.

```python
# pip install skforecast
import numpy as np, pandas as pd
from sklearn.linear_model import Ridge
from skforecast.model_selection import TimeSeriesFold, backtesting_forecaster
from skforecast.recursive import ForecasterRecursive

y = pd.Series(np.sin(np.arange(400) / 7), index=pd.date_range("2024-01-01", periods=400), name="flow")
f = ForecasterRecursive(estimator=Ridge(), lags=24)
cv = TimeSeriesFold(steps=14, initial_train_size=300)
metrics, pred = backtesting_forecaster(f, y=y, cv=cv, metric="mean_absolute_error")
```

The project ships fuller skills: https://github.com/skforecast/skforecast/tree/main/skills

Docs: https://skforecast.org/latest/
