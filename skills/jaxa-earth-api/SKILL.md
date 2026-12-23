---
name: jaxa-earth-api
description: JAXA Earth API, Japanese satellite data from Python. Use when fetching GSMaP rainfall, AMSR2 or GCOM-C sea temperature, soil moisture, NDVI or AW3D30 elevation for an area, or giving an agent those tools.
license: CC0-1.0
metadata:
  package: pypi:jaxa-earth
  version: "0.1.6"
  checked: "2026-12-23"
  example: ran
---

Look up the exact collection id and band in https://data.earth.jaxa.jp/app/mcp/catalog.v2.md; ids carry a version and change with it. Call the filters in the order shown, since `filter_bounds` depends on `filter_resolution`. Resolution is in pixels per degree and is capped at what the product has. The arrays are in `data.raster.img`, shaped (time, y, x, band). GCOM-C products have gaps under cloud; AMSR2 sees through cloud but misses the coast.

For an MCP server, download `mcp_server.py` from the documentation's MCP page, install `"mcp<2"` beside it and run it with Python. It offers collection search, images and spatial statistics. The index for agents is https://data.earth.jaxa.jp/llms.txt.

```python
# pip install jaxa-earth
from jaxa.earth import je

data = (je.ImageCollection("JAXA.G-Portal_GCOM-W.AMSR2_standard.L3-SST.daytime.v4_global_daily")
        .filter_date(["2026-06-01T00:00:00", "2026-06-03T00:00:00"])
        .filter_resolution(10)
        .filter_bounds([-10, 48, 0, 55])   # west, south, east, north
        .select("SST")
        .get_images())
stats = je.ImageProcess(data).calc_spatial_stats().timeseries
print(stats["mean"].ravel())
```

Docs: https://data.earth.jaxa.jp/api/python/
