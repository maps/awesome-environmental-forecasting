---
name: geoconformal
description: geoconformal, conformal prediction intervals for spatial models in Python. Use when adding location-specific uncertainty to a map, or when sample sites were chosen with unequal probability or in clusters.
license: CC0-1.0
metadata:
  package: pypi:geoconformal
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

geoconformal wraps any fitted regressor. The older classes (`GeoConformalSpatialRegression`, `GeoConformalRegressor`) weight calibration errors by distance. `GeoUniCP`, new in 0.4.0, instead weights them by how the sites were selected, which gives coverage, on average over the unsampled places, when you know the sampling design.

Set `design` to `"random"`, `"poisson"` (needs inclusion probabilities `pi`), `"stratified"` (`strata`), `"cluster"` (`clusters`) or `"audit"`. With estimated probabilities, as for sites chosen by access, the guarantee is lost; use `gate` and `gamma` in `predict`.

```python
# pip install geoconformal
import numpy as np
from geoconformal import GeoUniCP

rng = np.random.default_rng(0)
coords = rng.uniform(0, 10, (1500, 2))                 # projected units
X = np.c_[rng.normal(size=(1500, 2)), coords]
y = X[:, 0] + np.sin(coords[:, 0]) + 0.3 * rng.normal(size=1500)
pi = np.clip(0.6 * np.exp(-0.2 * coords[:, 0]), 0.1, 0.6)
obs = rng.random(1500) < pi
m = GeoUniCP(design="poisson", alpha=0.1).fit(X[obs], y[obs], coords[obs], pi=pi[obs])
res = m.predict(X[~obs], coords[~obs], pi=pi[~obs])    # res.lower, res.upper
```

`GeoUniCP` trains its own model, a random forest unless you pass a scikit-learn regressor as `mean_model`. In `GeoConformalSpatialRegression` pass `include_test_atom=True` for finite-sample validity; `GeoConformalRegressor` does this by default.

Docs: https://github.com/pengtum/geoconformal
