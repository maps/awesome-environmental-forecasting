---
name: chakrats-os-10m
description: ChakraTS-OS-10M, YHat Labs' small zero-shot forecaster with covariates. Use when forecasting on a CPU with known-future drivers for research, or when yhatmodels asks for a licence sign-in.
license: CC0-1.0
metadata:
  package: pypi:yhatmodels
  version: "0.1.4"
  checked: "2026-12-23"
  example: ran
---

Install `yhatmodels` 0.1.4 or later; earlier versions stopped at a browser sign-in for the licence, which is now a printed notice. The 42 MB weights download on first use. They are free for research, personal use, competitions and up to 90 days of internal evaluation. Production, client work and business decisions need a commercial licence. A paper, report, blog post or benchmark entry must cite the model as its model card asks and name it "ChakraTS-OS-10M". A public demo, or a copy of the model you pass on, must carry the notice "Built with ChakraTS-OS by YHat Labs" and a link to the licence.

Ask for `level=[80, 95]` or `quantiles=[...]`; the result is `(horizon, levels)` in increasing order. A plain 2-D array is separate series, and a 2-D array inside a list is one series with several targets. `known` covariates span history plus horizon. Dataframes work too, with `known` as column names. For long histories on a CPU use `preset="pro_lite"` or `"fast"`.

```python
# pip install yhatmodels
import numpy as np
from yhatmodels import ChakraTS

model = ChakraTS.from_pretrained("ChakraTS-OS-10M")
flow = 10 + np.sin(np.arange(500) / 24 * 6.283)
rain = np.random.rand(500 + 48)
q = model.forecast(flow, h=48, level=[80, 95])   # (48, 5), median in the middle
q = model.forecast(flow, h=48, known={"rain": rain}, quantiles=[0.1, 0.5, 0.9])
```

Docs: https://github.com/yhatlabs/yhatmodels/blob/main/docs/usage.md
