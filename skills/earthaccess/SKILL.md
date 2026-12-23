---
name: earthaccess
description: earthaccess, the Python client that searches, streams and downloads NASA Earthdata collections. Use when getting NASA data such as MODIS, HLS, GEDI or ICESat-2, or when porting pre-1.0 earthaccess code.
license: CC0-1.0
metadata:
  package: pypi:earthaccess
  version: "1.0.0"
  checked: "2026-12-23"
  example: read
---

Version 1.0.0 needs Python 3.12 or newer. `open()`, `download()` and `virtualize()` now read over HTTPS everywhere. Inside AWS us-west-2, pass `access="s3"` for direct bucket access; region detection was removed, and an S3 call takes granules from one provider at a time.

`search_data()` returns a `GranuleResults` object. It loops, indexes and passes to `open()` like a list; use `list(results)` where a real list is needed, and `results.to_gdf()` for footprints, which needs `earthaccess[geopandas]`. The query classes are now `DataGranulesQuery` and `DataCollectionsQuery`. `open()` and `download()` raise an error when any granule lacks a link for the chosen access. Searching works without a login; reading needs a free Earthdata account, from `~/.netrc` or `EARTHDATA_USERNAME` and `EARTHDATA_PASSWORD`.

```python
# pip install earthaccess
import earthaccess
results = earthaccess.search_data(
    short_name="ATL08", version="007",
    bounding_box=(-96, 40, -95.5, 40.5),        # west, south, east, north
    temporal=("2022-05-01", "2022-05-20"), count=5,
)
print(len(results), results[0].data_links())
earthaccess.login(strategy="netrc")
paths = earthaccess.download(results, local_path="data")
files = earthaccess.open(results)               # file objects for xarray or h5py
```

Docs: https://earthaccess.readthedocs.io
