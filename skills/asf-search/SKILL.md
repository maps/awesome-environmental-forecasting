---
name: asf-search
description: asf_search, a Python client for the Alaska Satellite Facility radar archive. Use when finding or downloading Sentinel-1, NISAR, ALOS, OPERA or UAVSAR products, or when UAVSAR searches stop matching.
license: CC0-1.0
metadata:
  package: pypi:asf-search
  version: "14.1.3"
  checked: "2026-12-23"
  example: read
---

Searching needs no login; downloading needs a free Earthdata account. Give `intersectsWith` as WKT with longitude first. Without `maxResults` a search returns everything it matches.

Version 14 regrouped UAVSAR into two collections, with processing levels `POLSAR` and `RPI`. Filter flights with `siteDescription`, which replaces `campaign` there. Old constants such as `PRODUCT_TYPE.AMPLITUDE` and `INTERFEROMETRY` still exist, but a UAVSAR search with them returns nothing and no error, as does one with `campaign`. Each UAVSAR result now bundles many files, so pick them with `find_urls(extension=".kmz")`, on one result or the whole list. NASA's NISAR science products have their own dataset, `DATASET.NISAR_SCIENCE_PRODUCTS`. Since 14.1 `search()` accepts `session=` directly.

```python
# pip install asf-search
import asf_search as asf
results = asf.search(
    dataset=asf.DATASET.SENTINEL1, processingLevel=asf.PRODUCT_TYPE.SLC,
    intersectsWith="POINT(-122.0 37.5)",
    start="2024-07-01", end="2024-07-15", maxResults=5,
)
print([r.properties["sceneName"] for r in results])
session = asf.ASFSession().auth_with_token("YOUR_EARTHDATA_TOKEN")
results.download(path="data", session=session)
```

Docs: https://docs.asf.alaska.edu/asf_search/basics/
