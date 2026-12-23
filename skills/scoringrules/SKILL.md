---
name: scoringrules
description: scoringrules, proper scoring rules (CRPS, energy, variogram, log, Brier) for NumPy, JAX and PyTorch. Use when scoring ensemble or parametric forecasts in Python, or when a backend= argument or energy_score warns.
license: CC0-1.0
metadata:
  package: pypi:scoringrules
  version: "0.12.0"
  checked: "2026-12-23"
  example: ran
---

scoringrules works on plain arrays and keeps gradients in JAX and PyTorch, so it fits training losses; `scores` covers labelled xarray data. It needs Python 3.12 or newer. Since 0.12.0 the array framework comes from the inputs: pass JAX or torch arrays to compute in that framework. `backend=` is deprecated, and `backend="jax"` or `"torch"` no longer converts NumPy inputs.

```python
# pip install scoringrules numba
import numpy as np, scoringrules as sr

obs = np.random.randn(100)
ens = obs[:, None] + np.random.randn(100, 21)          # members on the last axis
crps = sr.crps_ensemble(obs, ens, estimator="fair")    # observation first
crps_n = sr.crps_normal(obs, 0.0, 1.0)

obs_mv, ens_mv = np.random.randn(100, 3), np.random.randn(100, 21, 3)
es = sr.es_ensemble(obs_mv, ens_mv, m_axis=-2, v_axis=-1)

with sr.config_context(numba=False):                   # or sr.set_config(numba="auto")
    sr.crps_ensemble(obs, ens)
```

The default CRPS estimator is `"qd"`; name the estimator when you compare models with different ensemble sizes. Multivariate scores are `es_ensemble` and siblings; `energy_score` is deprecated. NumPy inputs use Numba when it is installed.

Docs: https://scoringrules.readthedocs.io/en/latest/
