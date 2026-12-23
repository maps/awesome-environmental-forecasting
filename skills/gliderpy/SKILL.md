---
name: gliderpy
description: gliderpy, underwater glider data from the US IOOS Glider DAC. Use when finding glider deployments in a region and time window, or loading their temperature and salinity profiles into pandas.
license: CC0-1.0
metadata:
  package: pypi:gliderpy
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Search with one fetcher, then use a fresh one for each download. Bounds from `query()` stay on the fetcher and would trim the download, and a second `to_pandas()` on the same fetcher returns the first result again even after you change `dataset_ids`.

```python
from gliderpy.fetchers import GliderDataFetcher

found = GliderDataFetcher().query(min_lat=39, max_lat=41, min_lon=-72, max_lon=-69,
                                  min_time="2016-09-01", max_time="2016-10-01")
print(found[["Title", "Dataset ID"]])

glider = GliderDataFetcher()
glider.dataset_ids = ["whoi_406-20160902T1700"]
df = glider.to_pandas()["whoi_406-20160902T1700"]
```

`dataset_ids` is a list, and `to_pandas()` returns a dict of DataFrames keyed by dataset ID. A dataset that comes back empty is left out of the dict without a message, so compare the keys with what you asked for. Version 2.0.0 removed `DatasetList`; `query()` does that job.

A bound of exactly 0 is read as unset, so pass 0.001 at the equator or Greenwich. Delayed-mode datasets are left out unless you ask with `delayed=True`. An `AttributeError` about `status_code` hides an error from the server; check the dataset ID and constraints. For the plotting methods, `pip install "gliderpy[plotting]"`.

Docs: https://ioos.github.io/gliderpy/
