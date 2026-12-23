---
name: hydrotools
description: hydrotools, NOAA tools for USGS water data and National Water Model evaluation. Use when fetching USGS streamflow into pandas, scoring a forecast, or replacing hydrotools.nwis_client.
license: CC0-1.0
metadata:
  package: pypi:hydrotools
  version: "4.0.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install hydrotools`. 4.0.0 has no `hydrotools.nwis_client`; use `hydrotools.waterdata_client`, with one client class per USGS Water Data collection (`DailyClient`, `ContinuousClient`, `LatestContinuousClient`, `PeaksClient`).

```python
import pandas as pd
from hydrotools.waterdata_client import DailyClient
from hydrotools.waterdata_client.transformers import to_optimized_dataframe

client = DailyClient(transformer=to_optimized_dataframe)
obs = client.get(monitoring_location_id="USGS-02146470", parameter_code="00060",
                 statistic_id="00003", limit=50_000,
                 datetime=[pd.Timestamp("2025-01-01"), pd.Timestamp("2025-02-15")])
obs = obs.sort_values("value_time")
```

Site ids carry the `USGS-` prefix. Without a transformer the client returns a list of dictionaries, and `to_dataframe` leaves `value` and `value_time` as text, so prefer `to_optimized_dataframe`. Rows come back unsorted. Flow stays in ft^3/s and times are UTC. Set `limit` high: it is the page size, 10 by default, so long records take many requests. No key is needed; `HYDROTOOLS_USGS_API_KEY` raises the rate limit.

`hydrotools.metrics.metrics` has `nash_sutcliffe_efficiency(observed, simulated)` and `kling_gupta_efficiency`.

Docs: https://noaa-owp.github.io/hydrotools
