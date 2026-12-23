---
name: earth2studio
description: Earth2Studio, NVIDIA's toolkit for AI weather models. Use when running or comparing pretrained global, regional or downscaling models with shared data sources, or moving pre-1.0 code to 1.0.
license: CC0-1.0
metadata:
  package: pypi:earth2studio
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 1.0.0 (November 2026) passes one `xarray.DataArray` where older code passed a tensor and a coordinate dictionary. `run.deterministic`, `run.ensemble` and `run.diagnostic` kept their form. Each model needs its own extra, for example `earth2studio[data,aurora]`.

```python
import numpy as np
from collections import OrderedDict
from earth2studio import run
from earth2studio.data import Random
from earth2studio.io import ZarrBackend
from earth2studio.models.px import Persistence
from earth2studio.statistics import rmse
grid = OrderedDict(lat=np.linspace(90, -90, 19), lon=np.linspace(0, 350, 36))
model, data = Persistence(["t2m", "z500"], grid), Random(grid)   # swap in a real model and GFS()
io = run.deterministic(["2026-12-01"], 4, model, data, ZarrBackend())
x = data(np.array(["2026-12-01"], dtype="datetime64[ns]"), ["t2m"])
error = rmse(["lat", "lon"])(x, x + 1)                           # one DataArray back
```

In your own loops call `y, state = model.initialize(x)`, then `model.step(y, state=state)`; iterators now yield the first forecast first. Metrics need truth with the same dimensions and coordinates. HRRR axes are `y` and `x`. Point an agent at `MIGRATION.md` for the rest.

The project ships 13 fuller skills: https://github.com/NVIDIA/earth2studio/tree/main/skills. Install with `npx skills add NVIDIA/earth2studio --skill earth2studio-discover`; the others for users are `earth2studio-get-started`, `-install`, `-data-fetch`, `-deterministic-forecast`, `-couple-models`, `-create-assimilation`, `-create-datasource`, `-create-diagnostic` and `-create-prognostic`, plus three for its developers.

Docs: https://nvidia.github.io/earth2studio/
