---
name: biolith
description: Biolith, a Python package for Bayesian occupancy and abundance models on NumPyro. Use when fitting occupancy, Royle-Nichols or N-mixture models in Python or on a GPU, or when arrays shaped for 0.0.x fail.
license: CC0-1.0
metadata:
  package: pypi:biolith
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Biolith covers in Python what unmarked and spOccupancy do in R. Install `pytest` with it: version 0.1.0 imports pytest in `biolith.models` without declaring it, so a plain `pip install biolith` fails on import.

Array shapes changed in 0.1.0. `obs` is now species x sites x periods x replicates, `obs_covs` is sites x periods x replicates x covariates, and `site_covs` stays sites x covariates. Add length-one axes for a single species or season. Species do not interact and periods are independent of one another, so use another package for species associations or colonisation and extinction.

`fit()` returns an object with posterior draws in `.samples` and the NumPyro run in `.mcmc`. Models include `occu`, `occu_rn`, `occu_cop`, `occu_cs` and `nmixture`. In 0.1.0 `waic()` scores each visit separately, so its values are not comparable with spOccupancy's; GitHub code from 14 December 2026 scores whole detection histories.

```python
# pip install biolith pytest
from biolith.models import occu, simulate
from biolith.utils import fit
data, truth = simulate(n_sites=100)
print({k: getattr(v, "shape", v) for k, v in data.items()})
res = fit(occu, **data, num_samples=200, num_warmup=200, num_chains=1)
print(res.samples["psi"].mean(), truth["z"].mean())
```

Docs: https://timm.haucke.xyz/biolith/
