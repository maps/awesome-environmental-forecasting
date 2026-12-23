---
name: spatialcv
description: spatialcv, scikit-learn splitters for spatial cross-validation in Python. Use when scoring a map model on clustered field samples with block, buffered, environmental, NNDM or kNNDM folds.
license: CC0-1.0
metadata:
  package: pypi:spatialcv
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install spatialcv`. Each splitter goes straight into `cv=` of `cross_val_score` or `GridSearchCV`.

```python
import spatialcv as scv
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import cross_val_score

coords, X, y = scv.make_spatial_regression(400, random_state=42)
grid = scv.make_prediction_grid(extent=10_000, n_per_side=40)
size = scv.estimate_autocorrelation_range(coords, y, model="auto").effective_range
block = scv.SpatialBlockKFold(5, block_size=size, coords=coords, random_state=0)
knndm = scv.KNNDMKFold(grid, n_splits=5, coords=coords, random_state=0)
for cv in (block, knndm):
    r2 = cross_val_score(RandomForestRegressor(random_state=0), X, y, cv=cv, scoring="r2")
    print(r2.mean(), scv.fold_diagnostics(cv, X, prediction_points=grid, coords=coords).W)
```

`KNNDMKFold` and `NNDMLeaveOneOut` take the prediction points first, and the kNNDM default is 10 folds. Pass `coords=` whenever `X` holds covariates. Distances are planar by default, so for longitude and latitude in degrees set `metric="haversine"`; block sizes and buffers are then in metres.

`fold_diagnostics` returns `W`, the mismatch between fold distances and prediction distances. Pick the design with the low `W`. It also accepts scikit-learn's own `KFold`. The R package CAST has the reference NNDM and kNNDM code.

Docs: https://geophilo.com/sdks/spatialcv/
