---
name: aurora
description: Aurora, Microsoft's Earth system forecast model. Use when making weather, wave or air-quality forecasts with Aurora weights, or when you need its hourly steps or ensemble from version 1.5.
license: CC0-1.0
metadata:
  package: pypi:microsoft-aurora
  version: "2.0.1"
  checked: "2026-12-23"
  example: read
---

Use `AuroraV1p5` for 0.25° weather from IFS HRES T0; the authors recommend it over the 2024 fine-tuned model, which `Aurora()` still loads. It takes 18 surface variables, 36 static ones and 13 pressure levels, and adds outputs such as 100 m wind, gusts, radiation, precipitation and snowfall. `AuroraV1p5Ensemble` has the same inputs and draws new noise on each run.

```python
# pip install microsoft-aurora
import torch
from aurora import AuroraV1p5Ensemble, rollout

model = AuroraV1p5Ensemble()
model.load_checkpoint()                     # 5 GB
model = model.eval().to("cuda")
hours = [1.0, 2.0, 3.0, 4.0, 5.0, 6.0]      # last one must be 6
with torch.inference_mode():
    members = [[p.to("cpu") for p in rollout(model, batch, steps=4, fine_lead_times=hours)]
               for _ in range(10)]
```

Build `batch` with `Batch` and `Metadata` as before; the static fields are in `aurora-0.25-v1.5-static.pickle` in the `microsoft/aurora` Hugging Face repository. Leave out `insolation` and the output-only variables, which the model fills, and pass snow depth `scaled_sd` unscaled.

The online docs describe `rollout_ensemble` and a `generator` argument that 2.0.1 does not have. Call `rollout` once per member. `AuroraWave`, `AuroraAirPollution` and `AuroraHighRes` (0.1°) remain on the earlier weights.

Docs: https://microsoft.github.io/aurora/models.html
