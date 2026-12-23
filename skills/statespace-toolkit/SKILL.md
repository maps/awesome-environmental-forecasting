---
name: statespace-toolkit
description: statespace-toolkit, Bayesian state-space models with precision samplers in Python. Use when you need fast joint draws of a latent path, stochastic volatility, unobserved components or mixed-frequency nowcasts.
license: CC0-1.0
metadata:
  package: pypi:statespace-toolkit
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

A Python version of Joshua Chan's MATLAB toolkit with the same function names, imported as `statespace_toolkit`. It draws the whole state path at once from its banded precision matrix, where Kalman-based samplers step through time.

`simulate_states(K, c, ndraws)` takes the sparse posterior precision `K` and the vector `c`, and returns three things: draws shaped (time, draws), the posterior mean, and the Cholesky factor. For a finished sampler call `ssm.models.uc` (trend plus gap with stochastic volatility), `ssm.models.sv` or `ssm.models.tvp_midas`. Results are structs with attribute access. For `uc`, `res.forecast.q` holds predictive quantiles for the next `horizon` periods; `sv` needs a separate call to `ssm.models.sv_forecast`, and `tvp_midas` puts its nowcast in `res.nowcast` when `X` has one row more than `y`. The tutorials read data that is only in the GitHub repository, so clone it to run them.

```python
import numpy as np, scipy.sparse as sp, statespace_toolkit as ssm
T, sig2, omega2 = 200, 1.0, 0.05
rng = np.random.default_rng(1)
y = np.cumsum(np.sqrt(omega2) * rng.standard_normal(T)) + rng.standard_normal(T)
H = ssm.diffmat(T)
K = H.T @ H / omega2 + sp.eye_array(T) / sig2      # precision of the trend given y
draws, trend, chol = ssm.simulate_states(K, y / sig2, 1000, rng=rng)
res = ssm.models.uc(y, gap="rw", trend="rw", nsim=2000, burnin=500, horizon=4, rng=1)
print(res.forecast.probs, res.forecast.q)
```

Install with `pip install statespace-toolkit`.

Docs: https://github.com/joshuaccchan/statespace-toolkit-python
