---
name: varunayan
description: varunayan, an R and Python package that fetches ERA5, CRU TS, HadEX3 and Indian (IMD) climate data for a box, GeoJSON area or point, with heat-stress indices. Use when extracting climate series for regions, above all in India.
license: CC0-1.0
metadata:
  package: cran:varunayan
  version: "0.4.0"
  checked: "2026-12-23"
  example: read
---

With 0.4.0 from CRAN, avoid `frequency = "daily"` for ERA5: every variable, rainfall and temperature included, is the 12:00 UTC value alone. Request `"hourly"` and combine the hours yourself, or install 0.5.0 (GitHub for R, `pip install varunayan` for Python), which uses all 24 hours and also corrects monthly pressure-level data and several rate and radiation variables.

ERA5 calls need a free Climate Data Store key, set with `setup_cds_credentials()`. `era5ify_geojson()` returns one row per grid cell by default; `level = "feature"` gives one area mean per polygon with a `feature_id`. With `convert_units = TRUE` (the default) temperature is in °C and precipitation in mm. The heat functions such as `heat_index()` and `wet_bulb_temperature()` take °C and percent and need no key.

```r
# install.packages("varunayan")
# 0.5.0: remotes::install_github("saketlab/varunayan", subdir = "R")
library(varunayan)
setup_cds_credentials(key = Sys.getenv("CDS_KEY"))
region <- system.file("extdata", "region.geojson", package = "varunayan")
x <- era5ify_geojson(
  request_id = "jan", variables = c("2m_temperature", "total_precipitation"),
  start_date = "2023-01-01", end_date = "2023-01-31",
  json_file = region, frequency = "hourly", level = "feature")
heat_index(temp_c = 35, rh = 60)
```

Docs: https://varunayan.saketlab.org/R/
