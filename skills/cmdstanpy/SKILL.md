---
name: cmdstanpy
description: CmdStanPy 2, the Python interface to CmdStan. Use when you compile and sample a Stan program from Python, reload saved Stan output, or port CmdStanPy 1.x code that uses compile, positional arguments or from_csv.
license: CC0-1.0
metadata:
  package: pypi:cmdstanpy
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

`CmdStanModel(...)` compiles at once, so the `compile` argument and the `.compile()` method are gone; use `force_compile=True` to rebuild. `stan_file` is the first argument.

In `sample` and the other methods only `data` may be passed by position. Write `metric` values as `inv_metric`, and `save_diagnostics` for the old `save_latent_dynamics`. Reload a saved run with `from_output_files`, which replaces `from_csv` and reads the extra files that new CmdStan writes. CmdStan is a separate install and must be 2.37 or newer: `install_cmdstan()` downloads and builds it with a C++ toolchain. Parallel builds can run out of memory in a small container, where `cores=1` succeeds.

```python
import cmdstanpy as csp
csp.install_cmdstan()                       # once
open("m.stan", "w").write("""
data { int<lower=0> N; array[N] int<lower=0> y; }
parameters { real<lower=0> lambda; }
model { lambda ~ exponential(0.1); y ~ poisson(lambda); }
""")
model = csp.CmdStanModel("m.stan")
fit = model.sample({"N": 4, "y": [3, 5, 2, 4]}, chains=4, seed=1, output_dir="out")
print(fit.summary(), fit.diagnose())
fit = csp.from_output_files("out")
```

Install with `pip install cmdstanpy`.

Docs: https://mc-stan.org/cmdstanpy/changes.html
