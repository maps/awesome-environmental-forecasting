---
name: wfde5-and-w5e5
description: WFDE5 and W5E5, bias-corrected ERA5 weather from 1979 to 2024. Use when driving hydrology, crop or land models that need corrected global forcing at half a degree.
license: CC0-1.0
metadata:
  package: url:https://cds.climate.copernicus.eu/datasets/derived-near-surface-meteorological-variables
  version: "3.1"
  checked: "2026-12-23"
  example: read
---

```python
import cdsapi

cdsapi.Client().retrieve("derived-near-surface-meteorological-variables", {
    "product": "wfde5",
    "variable": ["near_surface_air_temperature", "rainfall_flux"],
    "reference_dataset": "cru",
    "year": ["2024"], "month": ["07"],
    "version": "3_1",
}, "wfde5.zip")
```

Request version `3_1`. Version 3.0 (`deprecated_3_0`) puts too little precipitation in snowfall and too much in rainfall, mostly near freezing, so replace any rain or snow taken from it. Its total precipitation is not affected.

`wfde5` is hourly and covers land only. `w5e5` is daily and global, using WFDE5 on land and ERA5 over sea; it has its own variables, such as `precipitation` and `daily_maximum_near_surface_air_temperature`, and takes no `reference_dataset`. For WFDE5, `cru_and_gpcc` offers rainfall and snowfall only, corrected with more rain gauges.

Temperature is in kelvin. Rainfall and snowfall are separate fluxes in kg m-2 s-1; multiply by 3600 for mm per hour. You need a free Climate Data Store account, a key in `~/.cdsapirc`, and to accept the licence once on the website.

Docs: https://cds.climate.copernicus.eu/datasets/derived-near-surface-meteorological-variables
