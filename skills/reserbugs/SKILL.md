---
name: reserbugs
description: reserBUGS, reservoir computing for forecasts of species counts. Use when forecasting insect or other abundance series from climate or vegetation covariates in Python.
license: CC0-1.0
metadata:
  package: pypi:reserbugs
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

`ReservoirComputing` feeds covariates and lagged counts through a random reservoir into a Poisson, gamma or Tweedie regression, so forecasts are never negative. `family` defaults to `"tweedie"`.

`predict` needs `Y_init`, the last `n_lags` observed counts, as well as the future covariates, and `n_lags` must match the value given to `fit`. Call `predict` once per `fit`: the reservoir keeps its state, so a second call with the same input gives different numbers. For uncertainty call `sample_paths`, which refits with `N` different seeds and returns the paths plus a dict of mean and quantiles; that spread covers the choice of reservoir only, so it is too narrow for a prediction interval of counts. Installing brings in `pyhdf`, which has wheels for x86-64 Linux, Windows and Apple Silicon on macOS 26; on other platforms install the HDF4 headers first (`libhdf4-dev` on Debian). The ERA5 and MODIS download helpers need Copernicus and Earthdata accounts, and the model itself needs neither.

```python
# pip install reserbugs
import numpy as np
from reserbugs import ReservoirComputing

X = np.random.rand(60, 2)
counts = np.random.poisson(5 + 10 * X[:, 0]).astype(float)
rc = ReservoirComputing(reservoir_size=300, family="poisson")
rc.fit(X[:50], counts[:50], n_lags=1)
mean = rc.predict(X[50:], counts[49:50], n_lags=1)
paths, stats = rc.sample_paths(X[:50], counts[:50], X[50:], counts[49:50], n_lags=1, N=20)
```

Docs: https://github.com/JJ-Lab/reserBUGS
