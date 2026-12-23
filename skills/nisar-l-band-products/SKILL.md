---
name: nisar-l-band-products
description: NISAR, free L-band radar from NASA and ISRO for biomass, wetlands, soil moisture and ground motion. Use when cloud or canopy defeats Sentinel-1 or optical data, or when you need repeat radar from 2026 on.
license: CC0-1.0
metadata:
  package: url:https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/
  version: "1"
  checked: "2026-12-23"
  example: ran
---

Calibrated data opened to the public on 20 July 2026. Earlier samples carry `BETA` or `PROVISIONAL` in the collection name. Use the validated collections, such as `NISAR_L2_GCOV_V1`, and check `collectionName` on each result because a search can mix them.

For vegetation and wetlands start with `GCOV`, the geocoded polarimetric covariance product. `SME2` is soil moisture, `GUNW` is unwrapped interferograms and `GSLC` is geocoded complex data. Files are HDF5, and one GCOV scene here was 5 to 6 GB, so read the frequency and polarisation you need. Searching needs no login. Downloading needs a free NASA Earthdata account.

```python
# pip install asf_search
import asf_search as asf

aoi = "POLYGON((-119.6 34.2,-119.2 34.2,-119.2 34.6,-119.6 34.6,-119.6 34.2))"
hits = asf.search(dataset=asf.DATASET.NISAR, processingLevel=["GCOV"],
                  intersectsWith=aoi, maxResults=10)
for h in hits:
    print(h.properties["startTime"], h.properties["collectionName"], h.properties["url"])
# hits.download(path=".", session=asf.ASFSession().auth_with_token(TOKEN))
```

Docs: https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/
