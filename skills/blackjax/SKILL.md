---
name: blackjax
description: BlackJAX, samplers and variational inference for log densities written in JAX. Use when you have a JAX log density and want NUTS, MCLMC, SMC or Pathfinder without a modelling language.
license: CC0-1.0
metadata:
  package: pypi:blackjax
  version: "1.7.1"
  checked: "2026-12-23"
  example: ran
---

You supply a function from a parameter pytree to a log density; tuning and the sampling loop are separate calls. `warmup.run` returns the tuned state and a dict of parameters to pass to the sampler. `run_inference_algorithm` returns the final state and the history, and since 1.7.0 it compiles its own loop, which avoids a slowdown on JAX 0.10.2 and later.

Newer pieces: `multipathfinder`, whose importance-weighted draws can start chains (1.4), low-rank mass matrices (1.5) through `window_adaptation_low_rank`, its name since 1.6, and `rhat`, `ess_bulk` and `ess_tail` (1.6.1). Those diagnostics expect `(chain, draw)` as the first two axes. For a progress bar install `blackjax[progress]` and wrap the call in `with blackjax.progress_bar():`, which replaced the `progress_bar=True` argument in 1.6. Optimisers come from optax, since 1.4 dropped jaxopt.

```python
import jax, jax.numpy as jnp, blackjax
from blackjax.util import run_inference_algorithm
logdensity = lambda p: -0.5 * jnp.sum((p["x"] - 1.0) ** 2)
k1, k2 = jax.random.split(jax.random.key(0))
warmup = blackjax.window_adaptation(blackjax.nuts, logdensity)
(state, params), _ = warmup.run(k1, {"x": jnp.zeros(3)}, num_steps=500)
nuts = blackjax.nuts(logdensity, **params)
_, (states, info) = run_inference_algorithm(k2, nuts, num_steps=1000, initial_state=state)
print(blackjax.ess_bulk(states.position["x"][None]), info.is_divergent.sum())
```

Install with `pip install blackjax`.

Docs: https://blackjax-devs.github.io/blackjax/
