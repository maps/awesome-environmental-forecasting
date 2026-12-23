---
name: oceanbench
description: OceanBench, Mercator Ocean's benchmark for global ocean forecasts against reanalysis, analysis and observations. Use when scoring an ocean model or comparing it with published systems.
license: CC0-1.0
metadata:
  package: pypi:oceanbench
  version: "0.7.0"
  checked: "2026-12-23"
  example: ran
---

Since 0.7.0 `oceanbench evaluate challenger.py` prints its tables and writes `challenger.global.scores.json`. It no longer produces a notebook, and Jupyter is a separate install. The challenger file is Python that opens your forecast as `challenger_dataset`, with dimensions `first_day_datetime`, `lead_day_index`, `depth`, `latitude` and `longitude`.

The 1 degree data needs no login. The 1/12 degree track needs a free Copernicus Marine account. Data is read over the network, and one start date at 1 degree took about three minutes for one score table.

Train only on 1993 to 2019, because the benchmark covers later years. In 0.7.0, start a new Python session for each model you score with `oceanbench.metrics`, because a second one can be compared with the first one's reference data; `oceanbench evaluate` is not affected. The changelog says whether scores can be compared between versions. The next release will change mixed layer depth and observation scores, so quote the version. The licence is EUPL-1.2.

```python
# pip install oceanbench
from datetime import datetime
import oceanbench
ds = oceanbench.datasets.challenger.glonet_1_degree([datetime(2024, 1, 3)])
print(dict(ds.sizes))       # the layout your own forecast must follow
scores = oceanbench.metrics.rmsd_of_variables_compared_to_glorys_reanalysis(ds)
print(scores)               # one row per variable and depth, one column per lead day
# full evaluation: oceanbench evaluate challenger.py
```

Docs: https://oceanbench.edito.eu/documentation/get-started/
