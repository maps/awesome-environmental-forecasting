---
name: gpboost
description: GPBoost, tree boosting combined with Gaussian processes and random effects. Use when tabular data has spatial, space-time or grouped correlation, or when modelling zero-heavy rainfall or catch data.
license: CC0-1.0
metadata:
  package: pypi:gpboost
  version: "1.9.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install gpboost`; on macOS it also needs OpenMP (`brew install libomp`). The API follows LightGBM, with the random effects in a `GPModel`.

```python
import numpy as np, gpboost as gpb
rng = np.random.default_rng(1); n = 500
coords, X = rng.uniform(size=(n, 2)), rng.uniform(size=(n, 2))
y = 2 * X[:, 0] + np.sin(6 * coords[:, 0]) + rng.normal(scale=0.3, size=n)
gp_model = gpb.GPModel(gp_coords=coords, cov_function="matern", cov_fct_shape=1.5,
                       likelihood="gaussian", gp_approx="vecchia")
bst = gpb.train(params={"learning_rate": 0.05, "max_depth": 3, "verbose": 0},
                train_set=gpb.Dataset(X, y), gp_model=gp_model, num_boost_round=50)
pred = bst.predict(data=X[:5], gp_coords_pred=coords[:5], predict_var=True, pred_latent=False)
print(pred["response_mean"], pred["response_var"])
```

`predict()` returns a dictionary. The default is an exact GP, so set `gp_approx="vecchia"` for more than a few thousand points.

Since 1.7.1 the likelihood is `"hurdle_gamma"`, and its predictor describes the mean of the positive values. The old name `"zero_inflated_gamma"` still runs with no warning but now fits this new model, where before it described the overall mean. Reinterpret coefficients from earlier versions.

Space-time covariances such as `"space_time_gneiting"` take time as the first column of `gp_coords`. Leave thread settings unset; the project asks agents not to add `num_threads=1`.

Docs: https://gpboost.readthedocs.io/en/latest/Python_package.html
