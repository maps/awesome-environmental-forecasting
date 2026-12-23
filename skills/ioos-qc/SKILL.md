---
name: ioos-qc
description: ioos_qc, QARTOD quality-control tests for ocean and coastal sensor data. Use when flagging spikes, flat lines or out-of-range values in buoy, mooring, glider or gauge time series.
license: CC0-1.0
metadata:
  package: pypi:ioos-qc
  version: "3.1.1"
  checked: "2026-12-23"
  example: ran
---

Put the tests in a config keyed by column name, then run it over a DataFrame `df` with `time` and `sst` columns.

```python
from ioos_qc.config import Config
from ioos_qc.streams import PandasStream
from ioos_qc.stores import PandasStore

config = Config({"sst": {"qartod": {
    "gross_range_test": {"fail_span": [-2, 35], "suspect_span": [5, 30]},
    "spike_test": {"suspect_threshold": 0.8, "fail_threshold": 3}}}})
store = PandasStore(PandasStream(df, time="time").run(config))
store.compute_aggregate(name="rollup")
flags = store.save(write_data=False, write_axes=False)
```

This gives one column per test, such as `sst_qartod_spike_test`, plus `qartod_rollup`. Flags are 1 good, 2 not evaluated, 3 suspect, 4 fail and 9 missing. The spike test also flags the neighbours of a spike, so review those points before dropping them. `flat_line_test` thresholds are in seconds. Give it a `tolerance` above 0, such as 0.01, because the default of 0 never flags anything.

Version 3.0.0 (August 2026) needs Python 3.11 and takes `bbox` out of `location_test`. Use `location_bounds_test` for a bounding box or polygon, and `location_on_land_test` to catch positions on land, which needs `pip install "ioos-qc[extras]"`. Choose spans from local climatology, since the numbers above are only an illustration.

Docs: https://ioos.github.io/ioos_qc/
