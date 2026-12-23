---
name: earthlens
description: earthlens, a Python package that fetches climate, satellite, ocean and hazard data from about 60 providers through one call. Use when a script needs clipped GeoTIFFs or tables from several sources.
license: CC0-1.0
metadata:
  package: pypi:earthlens
  version: "0.35.1"
  checked: "2026-12-23"
  example: ran
---

Everything lives in `earthlens.core`; import from there. The plain install covers open sources such as CHIRPS (`data_source="chirps"`). Others need an extra, for example `earthlens[ecmwf]` or `earthlens[gee]`, plus that provider's own login. `find("precipitation")` lists which installed sources hold a dataset; sources whose extra is missing are skipped, so a short list may only mean a small install. It also stops at 10 or 20 names per source without saying so, and leaves out the dataset used below.

`variables` maps a dataset name to a list of variable names. Copy the name from the full list, `EarthLens.catalog("chirps").datasets`. Extents are `lat_lim` and `lon_lim`, each `[min, max]`. `temporal_resolution` defaults to "daily". `download()` returns the file paths. The package releases almost weekly with breaking changes in minor versions, so pin the version.

```python
# pip install "earthlens==0.35.1"
from earthlens.core import EarthLens
print(sorted(EarthLens.catalog("chirps").datasets))
lens = EarthLens(
    data_source="chirps", temporal_resolution="monthly",
    start="2023-01-01", end="2023-02-28",
    variables={"global-monthly": ["precipitation"]},
    lat_lim=[37.0, 38.0], lon_lim=[23.0, 24.0], path="data/chirps",
)
paths = lens.download()      # one clipped GeoTIFF per month
```

Docs: https://serapeum-org.github.io/earthlens/
