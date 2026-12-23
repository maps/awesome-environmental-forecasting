---
name: statsmodels
description: statsmodels, statistical models and tests for Python. Use when code passes seed or random_state, unpacks adfuller, kpss or acf, or warns about result_object after upgrading to 0.15.
license: CC0-1.0
metadata:
  package: pypi:statsmodels
  version: "0.15.0"
  checked: "2026-12-23"
  example: ran
---

Use `rng=` wherever you would have written `seed=` or `random_state=`. The release notes say the old names only warn, but `simulate(random_state=...)` on a SARIMAX result raised a `TypeError` in 0.15.0.

Many functions now return named tuples that unpack as before. Where the number of values would change, 0.15 keeps the old tuple and warns, and 0.16 switches over. That group includes `adfuller`, `kpss`, `acf` with only one of `alpha` and `qstat`, `acorr_breusch_godfrey` and `het_arch`. Pass `result_object=True` and read fields by name, such as `.pvalue`, so the code works in both versions. Options given as strings are now validated and raise `ValueError` when misspelt. Formulas can use `formulaic` as well as `patsy`.

```python
# pip install statsmodels
import numpy as np, statsmodels.api as sm
from statsmodels.tsa.stattools import adfuller

y = 10 + np.cumsum(np.random.default_rng(1).normal(size=200))
print(adfuller(y, result_object=True).pvalue)
res = sm.tsa.SARIMAX(y, order=(1, 1, 1)).fit(disp=False)
interval = res.get_forecast(12).conf_int(alpha=0.1)
paths = res.simulate(12, anchor="end", rng=42)
```

The project ships a fuller skill: https://github.com/statsmodels/statsmodels/blob/main/.agents/skills/statsmodels/SKILL.md

Docs: https://www.statsmodels.org/stable/release/version0.15.0.html
