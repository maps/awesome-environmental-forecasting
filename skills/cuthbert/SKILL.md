---
name: cuthbert
description: cuthbert, JAX filters and smoothers for state-space models. Use when you need Kalman, ensemble Kalman, particle or discrete filtering that works with jit, grad and vmap, or a parallel-in-time smoother.
license: CC0-1.0
metadata:
  package: pypi:cuthbert
  version: "0.1.3"
  checked: "2026-12-23"
  example: ran
---

Reach for it over dynamax when the model needs sequential Monte Carlo, or when you already have the model matrices and want only the inference. It has no model classes: you pass functions that map the inputs of one time step to parameters.

Covariances go in and come out as Cholesky factors (`chol_P0`, `chol_Q`, `chol_R`, `states.chol_cov`). Returned factors can have negative diagonals, so form `L @ L.T` before you read off a standard deviation. `model_inputs` has T rows and the output has T + 1, because row 0 is the initial state. The Kalman and ensemble filters skip a NaN observation; in a particle filter your own density has to handle it. `log_normalizing_constant` is cumulative, so the log likelihood is its last element. `parallel=True` suits the Gaussian and discrete methods. Particle and ensemble filters need `key=`. Importing `filter` hides the Python builtin.

```python
import jax.numpy as jnp
from cuthbert import filter, smoother
from cuthbert.gaussian import kalman
y = jnp.array([[0.9], [1.4], [jnp.nan], [2.2]])
I = jnp.eye(1)
dynamics = lambda yt: (I, jnp.zeros(1), 0.3 * I)           # F, c, chol_Q
observe = lambda yt: (I, jnp.zeros(1), 0.5 * I, yt)        # H, d, chol_R, y
kf = kalman.build_filter(jnp.zeros(1), I, dynamics, observe)
states = filter(kf, y, kf.init_prepare(), parallel=True)
smoothed = smoother(kalman.build_smoother(dynamics), states)
print(states.log_normalizing_constant[-1], smoothed.mean)
```

Install with `pip install cuthbert`.

Docs: https://state-space-models.github.io/cuthbert/
