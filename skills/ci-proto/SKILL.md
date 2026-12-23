---
name: ci-proto
description: ci-proto, Continuous Intelligence's 167M-parameter zero-shot forecaster. Use when forecasting related series jointly from very long histories, or checking whether ci-proto may go into a product.
license: CC0-1.0
metadata:
  package: pypi:continuousintelligence
  version: "0.4.1"
  checked: "2026-12-23"
  example: read
---

The package is `continuousintelligence`; the first load downloads two checkpoints, 1.3 GB in all. History is `[variables, time]` as an array or tensor, or a dataframe with one column per variable. Arrays come back as `[variables, 9 quantiles, horizon]`; a dataframe comes back with `(variable, quantile)` columns. Set `horizon`, which defaults to 320 steps.

Series passed together are forecast jointly and assumed to end at the same time. If their cutoffs differ, pass per-series `timestamps`, or a later series leaks the future into an earlier one. Calendar effects are used only when the model has dates: pass `timestamps` and `freq` with an array, or give the dataframe a `DatetimeIndex`. Histories above 16,384 steps switch to the second checkpoint.

```python
# pip install continuousintelligence
import continuousintelligence as ci

model = ci.load_model("ContinuousIntelligence/ci-proto")
history = ci.load_example()              # tensor [variables, time]
q = model.forecast(history, horizon=24)  # [variables, 9, 24]
median = q[:, 4]
```

The licence allows research and commercial use. Anything you distribute or offer publicly must carry its attribution text, and you must notify the company once; purely internal use is exempt.

Docs: https://github.com/continuousintelligence/ci
