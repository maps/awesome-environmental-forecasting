---
name: copernicus-land-monitoring-service
description: Copernicus Land Monitoring Service (CLMS) vegetation, snow, water and land cover layers, now in the Copernicus Data Space catalogue. Use when you need NDVI, LAI, phenology, tree cover, mowing or snow layers for a site.
license: CC0-1.0
metadata:
  package: pypi:pystac-client
  version: "none"
  checked: "2026-12-23"
  example: ran
---

CLMS data moved to the Copernicus Data Space Ecosystem. The global products came first, and European ones have been following since March 2026. Search the Data Space STAC catalogue, where 221 collections start with `clms_`. Names follow `clms_<variable>_<area>_<resolution>_<frequency>_<version>`. Many end in the file format, such as `_cog`, `_nc` or `_geojson`.

Watch the version: `clms_ndvi_global_300m_10daily_v2_cog` stops at the end of 2025 and `v3` runs from 2014 to now, so use one version for a whole series. European tree cover, crops, grassland and mowing layers are under `clms_vlcc_`, and snow and water under `clms_wsi_`.

Searching needs no login. Asset links are `s3://eodata/...`, which need free Data Space S3 keys and the endpoint `eodata.dataspace.copernicus.eu`.

```python
# pip install pystac-client
from pystac_client import Client

cat = Client.open("https://stac.dataspace.copernicus.eu/v1/")
hits = cat.search(collections=["clms_ndvi_global_300m_10daily_v3_cog"],
                  datetime="2026-06/2026-12", max_items=5)
for item in hits.items():
    print(item.datetime, item.assets["ndvi"].href)
```

Docs: https://land.copernicus.eu/en
