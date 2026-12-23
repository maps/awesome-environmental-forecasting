---
name: pypomp
description: pypomp, the pomp method for partially observed Markov process models in Python and JAX. Use when you fit a mechanistic simulator, such as an epidemic or population model, to a time series by iterated filtering.
license: CC0-1.0
metadata:
  package: pypi:pypomp
  version: "1.5.0"
  checked: "2026-12-23"
  example: ran
---

Python counterpart of the R package pomp, with GPU support and particle filters you can differentiate. It needs Python 3.12 or newer.

Methods such as `pfilter`, `mif` and `train` return `None`. They append to the model's history, and `model.results()` gives the latest as a data frame. `mif` and `train` also update `model.theta`. The random walk passed to `mif` must name every parameter, so give the fixed ones 0. Models whose process draws discrete counts get a zero gradient from plain `train`: add a `_logw` state and pass `dpop=True` (since 1.2.0). The log likelihood reported by `mif` comes from the perturbed model, so rerun `pfilter` for the one you quote.

```python
import jax, pypomp as pp
model = pp.models.sir()
est = {"beta1": 0.02, "beta2": 0.02, "beta3": 0.02}
rw = pp.RWSigma({p: est.get(p, 0.0) for p in model.canonical_param_names})
model.mif(J=200, M=3, rw_sd=rw.geometric_cooling(0.5), key=jax.random.key(1))
model.pfilter(J=200, reps=3)
print(model.results()[["logLik", "se"]])
```

Install with `pip install pypomp`.

Docs: https://pypomp.readthedocs.io
