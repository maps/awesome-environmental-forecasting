---
name: numpyro-forecast
description: numpyro-forecast, Bayesian forecasting with plain NumPyro models. Use when you write a time-series model in NumPyro and want horizon handling, backtests and CRPS, or are moving off pyro.contrib.forecast.
license: CC0-1.0
metadata:
  package: pypi:numpyro-forecast
  version: "0.5.1"
  checked: "2026-12-23"
  example: ran
---

A functional port of Pyro's forecasting module. There is no `Forecaster` class: you write a function `(covariates, data=None)`, fit it with any NumPyro SVI or MCMC, and pass a plain dict of posterior draws to `forecast`.

Time is axis -2 and the observation dimension is -1, so a single series has shape `(time, 1)`. The horizon is however many rows `covariates` has beyond `data`; with no covariates, pass an array of shape `(duration, 0)`. `innovations` registers the training site and a separate `_future` site. It needs Python 3.12 or newer. For PyMC models use pymc-forecast.

```python
import jax.numpy as jnp, numpyro, numpyro.distributions as dist
from jax import random
from numpyro.infer import MCMC, NUTS
from numpyro_forecast import Horizon, forecast, innovations, predict
def model(covariates, data=None):
    h = Horizon.from_data(covariates, data)
    scale = numpyro.sample("scale", dist.LogNormal(-2.0, 1.0))
    sigma = numpyro.sample("sigma", dist.LogNormal(-2.0, 1.0))
    drift = innovations(h, "drift", dist.Normal(0.0, scale))
    predict(h, dist.Normal(0.0, sigma), jnp.cumsum(drift, axis=-2))
y = jnp.cumsum(0.1 * random.normal(random.key(0), (60, 1)), axis=0)
mcmc = MCMC(NUTS(model), num_warmup=300, num_samples=300, progress_bar=False)
mcmc.run(random.key(1), jnp.zeros((60, 0)), y)
draws = forecast(random.key(2), model, mcmc.get_samples(), y, jnp.zeros((72, 0)))
```

Docs: https://juanitorduz.github.io/numpyro_forecast/
