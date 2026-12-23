---
name: bantham
description: Bantham, digiLab's small pretrained forecasters for physical series, run through ONNX on a CPU. Use when you need the probability that a level, flow or temperature crosses a threshold.
license: CC0-1.0
metadata:
  package: pypi:bantham
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Bantham returns joint sample paths, so it can answer event questions that separate quantiles cannot: the chance of crossing a threshold at any step, for several steps running, or by a given time. Models are `digiLab-ai/bantham-1.2M` and `-4.7M`, 6.5 and 20 MB. It needs no PyTorch. Use the `hub` extra to download weights, and Python 3.11 or later.

Arrays are `(batch, variates, time)` with NaN for gaps; `known_covariates` span context plus horizon. Only the last 512 steps of context are read, without a warning. `floor` and `ceiling` are hard limits on every path. Conditions refer to a target by name, so pass `target_names` to `forecast`. `quantiles` has its 11 levels on the last axis, and `paths` is `(batch, 128, variates, horizon)`.

```python
# pip install "bantham[hub]"
import bantham, numpy as np
from bantham.events import above

model = bantham.Forecaster.from_pretrained("digiLab-ai/bantham-1.2M")
stage = 5 + np.cumsum(np.random.randn(1, 2, 512) * 0.1, -1)
rain = np.random.rand(1, 1, 512 + 64)
fc = model.forecast(stage, prediction_length=64, known_covariates=rain, floor=0.0,
                    target_names=["upstream", "gauge"])
flood = above("gauge", 6.0)
fc.prob(flood), fc.prob(flood.for_at_least(6)), fc.prob_by(flood)
```

Docs: https://digilab-ai.github.io/bantham/quickstart/
