---
name: timer-s1
description: Timer-S1, Tsinghua's 8.3B-parameter univariate forecaster on Hugging Face. Use when you have a GPU with 40 GB or more and want zero-shot quantile forecasts from long histories.
license: CC0-1.0
metadata:
  package: hf:thuml/Timer-S1
  version: "none"
  checked: "2026-12-23"
  example: read
---

Timer-S1 is a mixture-of-experts model with 0.75B active parameters per token and up to 11,520 steps of context. It has no pip package: load it through `transformers` with `trust_remote_code=True`, which runs Python from the model repository. The card pins `transformers~=4.57.1`, so give it its own environment if other work needs version 5.

Input is `(batch, time)`, one variable per row, without covariates. `generate` returns quantiles 0.1 to 0.9 on the middle axis, `(batch, 9, horizon)`, so index 4 is the median. The authors advise a GPU with at least 40 GB of memory. If it runs out, shorten the context, lower the batch size, or set `model.config.use_cache = False`, which costs nothing for horizons up to 256.

```python
# pip install torch accelerate "transformers~=4.57.1"
import torch
from transformers import AutoModelForCausalLM

model = AutoModelForCausalLM.from_pretrained("thuml/Timer-S1", trust_remote_code=True, device_map="auto")
series = torch.randn(1, 2880).to(model.device)
q = model.generate(series, max_new_tokens=256, revin=True)   # (1, 9, 256)
median = q[:, 4]
```

Docs: https://huggingface.co/thuml/Timer-S1
