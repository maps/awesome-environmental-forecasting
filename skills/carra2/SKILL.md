---
name: carra2
description: CARRA2, the Copernicus pan-Arctic reanalysis at 2.5 km for 1986 to 2025. Use when ERA5 is too coarse for Arctic or sub-Arctic weather, snow, sea ice or wind over a study area.
license: CC0-1.0
metadata:
  package: pypi:cdsapi
  version: "none"
  checked: "2026-12-23"
  example: read
---

CARRA2 covers the whole Arctic, where the first CARRA covered two smaller domains from 1991. The complete 1986 to 2025 record arrived on 27 May 2026. The first batch, published on 10 December 2025, held only 24 of those years, with gaps between them.

Two Climate Data Store entries hold it. `reanalysis-pan-carra` has 3-hourly analyses and hourly forecasts to 18 hours. `reanalysis-pan-carra-means` has daily and monthly values, which is the smaller pull. The grid is polar stereographic, so select by projected coordinates or use the `area` box. Known gaps in the means: wind gust is absent, surface runoff and fog are missing for long periods, and minimum and maximum temperature have holes. Check for missing days before computing extremes. A free Climate Data Store token is needed, and you accept the licence on the dataset page once.

```python
# pip install "cdsapi>=0.7.7"
import cdsapi

cdsapi.Client().retrieve("reanalysis-pan-carra-means", {
    "time_aggregation": "daily", "level_type": "single_levels",
    "variable": ["2m_temperature"], "product_type": "analysis_based",
    "year": ["2020"], "month": ["03"], "day": ["01", "02"],
    "data_format": "netcdf",
    "area": [80, 10, 76, 30]}, "carra2.nc")   # north, west, south, east
```

Docs: https://cds.climate.copernicus.eu/datasets/reanalysis-pan-carra-means
