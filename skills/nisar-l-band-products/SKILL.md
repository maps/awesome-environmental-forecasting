---
name: nisar-l-band-products
description: NISAR, free L-band radar from NASA and ISRO for biomass, wetlands, soil moisture and ground motion. Use when cloud or canopy defeats Sentinel-1 or optical data, or when you need repeat radar from late 2025 on.
license: CC0-1.0
metadata:
  package: url:https://asf.alaska.edu/notices/nisar-l-band-data-now-publicly-available/
  version: "1"
  checked: "2026-12-23"
  example: ran
---

Data come at three levels of maturity, and one search can mix them, so check `collectionName` on each result. The first 25 sample products came out on 23 January 2026 and a larger beta set on 27 February 2026; neither is fully calibrated. Provisional data followed on 20 July 2026. Validated collections, such as `NISAR_L2_GCOV_V1`, opened on 6 November 2026 for scenes from 21 October 2026 on; most earlier scenes are due to be reprocessed in 2027. There are no scenes from 27 July to 10 August 2026. Soil moisture (`SME2`) is still provisional and not fully calibrated.

For vegetation and wetlands start with `GCOV`, the geocoded polarimetric covariance product. `SME2` is soil moisture, `GUNW` is unwrapped interferograms and `GSLC` is geocoded complex data. Files are HDF5 and GCOV scenes are large, so read the frequency and polarisation you need. Searching needs no login. Downloading needs a free NASA Earthdata account.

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

Docs: https://nisar-docs.asf.alaska.edu/availability-overview/
