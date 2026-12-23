---
name: toto-2-0
description: Toto 2.0, Datadog's multivariate zero-shot forecasters. Use when forecasting many related sensor series jointly, or when moving from toto-ts (Toto 1.0) to version 2.
license: CC0-1.0
metadata:
  package: pypi:toto-2
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Install `toto-2` and import `toto2`; it needs Python 3.12 or newer. The project's README installs the same package through its umbrella, `pip install toto-models`. The `toto-ts` package holds Toto 1.0, which is still the one to use for fine-tuning or exogenous variables, since 2.0 supports neither. Checkpoints are `Datadog/Toto-2.0-4m`, `-22m`, `-313m`, `-1B` and `-2.5B`.

`forecast` takes a dict of tensors and returns quantiles 0.1 to 0.9 on the first axis: `(9, batch, variates, horizon)`. Give variates the same `series_ids` value to forecast them together. Use `decode_block_size=None` for short horizons and `768` for horizons near 1000 steps or longer. Leave `has_missing_values` at `True` whenever the mask contains `False`.

```python
# pip install toto-2
import torch
from toto2 import Toto2Model

model = Toto2Model.from_pretrained("Datadog/Toto-2.0-4m").eval()
target = torch.randn(1, 2, 512)   # (batch, variates, time)
q = model.forecast({"target": target,
                    "target_mask": torch.ones_like(target, dtype=torch.bool),
                    "series_ids": torch.zeros(1, 2, dtype=torch.long)},
                   horizon=96, decode_block_size=None, has_missing_values=False)
median = q[4]   # (1, 2, 96)
```

Docs: https://github.com/DataDog/toto
