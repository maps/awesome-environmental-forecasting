---
name: cd-dynamax
description: cd-dynamax, state-space models with continuous-time dynamics and discrete observations in JAX. Use when observations arrive at irregular times and you need filtering, smoothing, forecasts or parameter fits.
license: CC0-1.0
metadata:
  package: pypi:cd-dynamax
  version: "0.6.0"
  checked: "2026-12-23"
  example: ran
---

Extends dynamax to stochastic differential equations observed at arbitrary times, so you pass the observation times instead of resampling to a grid. The import name is `cd_dynamax`.

`t_emissions` must have shape `(n, 1)`; a flat vector raises an `IndexError`. A NaN in the data makes the likelihood NaN unless you pass `emission_mask`, True where a value was observed (linear models since 0.4.2, nonlinear Gaussian models since 0.6.0). `initialize` returns parameters and their properties, and `fit_sgd` needs both. `ContDiscreteNonlinearGaussianSSM` and `ContDiscreteNonlinearSSM` cover nonlinear drift and non-Gaussian observations. In our run the default parameters printed many "matrix is not positive definite" warnings while the results stayed finite.

```python
import jax.numpy as jnp, jax.random as jr
from cd_dynamax import ContDiscreteLinearGaussianSSM
model = ContDiscreteLinearGaussianSSM(state_dim=2, emission_dim=1)
params, props = model.initialize(jr.PRNGKey(0))
t = jnp.array([0.0, 0.4, 1.7, 1.9, 3.5])[:, None]
_, y = model.sample(params, jr.PRNGKey(1), num_timesteps=5, t_emissions=t)
y = y.at[2, 0].set(jnp.nan)
seen = ~jnp.isnan(y)
print(model.marginal_log_prob(params, y, t_emissions=t, emission_mask=seen))
post = model.smoother(params, y, t_emissions=t, emission_mask=seen)
```

Install with `pip install cd-dynamax`.

Docs: https://hd-uq.github.io/cd_dynamax/
