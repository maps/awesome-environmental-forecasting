---
name: chronax
description: Chronax, statistical forecasting models in JAX. Use when a JAX workflow needs ARIMA, ETS, Theta, TBATS or GARCH forecasts on a GPU or TPU, or when a model from its README fails to import.
license: CC0-1.0
metadata:
  package: pypi:chronax
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Models take one series: `fit(y)` returns the model and `predict(h, level=[...])` returns a dict with `mean`, `lo-95` and `hi-95`. Models with conformal intervals only need `conformal_params` for that: without it `CrostonClassic` raises an error and `AutoCES` returns the mean alone. For many series use `BatchedForecaster`. For tables of series without JAX, StatsForecast is the parent project these models are ported from.

The PyPI release holds the 28 classical models only. The README also describes 31 neural models, which are in the GitHub source; install them with `pip install git+https://github.com/Smlcrm/Chronax.git`. The seasonal period has different names: `season_length` in `AutoETS`, `period` in `AutoARIMA`. In our check the PyPI version gave a flat AutoETS forecast for the README's 24-month airline example, where the README prints a seasonal one, and `AutoARIMA` gave 95% intervals hundreds of units wide on a sine wave of height 3 with little noise. Compare forecasts and intervals against `SeasonalNaive`.

```python
# pip install chronax
import jax.numpy as jnp
from chronax.models import AutoETS

y = 10 + 3 * jnp.sin(jnp.arange(96) / 12 * 6.283)
model = AutoETS(season_length=12).fit(y)
fc = model.predict(h=6, level=[95])
fc["mean"], fc["lo-95"], fc["hi-95"]
```

Docs: https://github.com/Smlcrm/Chronax
