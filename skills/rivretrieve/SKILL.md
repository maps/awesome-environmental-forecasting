---
name: rivretrieve
description: RivRetrieve, a Python package for discharge, stage and water temperature from 43 river agencies. Use when finding gauges and downloading river observations across countries in one format.
license: CC0-1.0
metadata:
  package: pypi:rivretrieve
  version: "0.3.1"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install rivretrieve`; it needs Python 3.13. This is the successor to RivRetrieve-Python, and its interface is new: find, pick, fetch.

```python
import rivretrieve as rr

gauges = rr.find(provider="usgs_nwis", quantity="discharge", frequency="P1D", statistic="mean")
picked = rr.pick(gauges, station=["07374000"])
result = rr.fetch(picked, start="2023-01-01", end="2023-01-10")
print(result.issues)             # check this even when rows come back
df = result.to_pandas()
info = rr.metadata(picked)
```

`rr.find()` searches a packaged catalogue offline, and only `rr.fetch()` contacts the agency. `result.data` is a Polars table. Discharge is in m3/s; read `time` together with the `time_zone` column, which can be `unknown`.

It does no quality control, gap filling or averaging, so ask for a frequency the agency publishes. Agency flags come with `to_pandas(annotations=True)`. Brazil (`br_ana`) and Norway (`no_nve`) need credentials, and some agencies publish raw and checked variants that you choose with `rr.pick(..., variant=)`.

0.3.0 removes `view=` from `rr.metadata()`; use `extra=True` for agency-specific columns. Expect more breaking changes.

Docs: https://rivretrieve.github.io/
