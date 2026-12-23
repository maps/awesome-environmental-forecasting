---
name: numpyro
description: NumPyro, probabilistic programming on JAX. Use when you write or predict from a NumPyro model, especially with deterministic sites in Predictive or the variance of truncated distributions.
license: CC0-1.0
metadata:
  package: pypi:numpyro
  version: "0.23.0"
  checked: "2026-12-23"
  example: ran
---

`Predictive` recomputes deterministic sites from their parents, so predictions on new inputs have the right shape. Since 0.22.0 the switch is `condition_deterministic`, False by default; True reuses the stored values, which are stale for new data. It is the reverse of the older `exclude_deterministic`, which still works with a warning. `return_sites` controls what comes back.

Truncated distributions expose `variance`, as other distributions do, in place of `var`. Hurdle distributions arrived in 0.22.0 too. Pass keys from `jax.random.key`.

```python
import jax, jax.numpy as jnp, numpyro, numpyro.distributions as dist
from numpyro.infer import MCMC, NUTS, Predictive
def model(x, y=None):
    b = numpyro.sample("b", dist.Normal(0, 1).expand([2]))
    mu = numpyro.deterministic("mu", b[0] + b[1] * x)
    numpyro.sample("y", dist.Normal(mu, 0.5), obs=y)
x = jnp.linspace(0, 1, 40)
y = 1 + 2 * x + 0.5 * jax.random.normal(jax.random.key(0), (40,))
mcmc = MCMC(NUTS(model), num_warmup=300, num_samples=300, progress_bar=False)
mcmc.run(jax.random.key(1), x, y)
pred = Predictive(model, mcmc.get_samples())(jax.random.key(2), jnp.array([1.1, 1.2]))
```

Install with `pip install numpyro`.

Docs: https://num.pyro.ai/en/stable/
