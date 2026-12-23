---
name: readnoaa
description: readnoaa, an R client for NOAA GHCN-Daily station records and 1991-2020 climate normals without an API key. Use when getting daily, monthly or annual station weather in R, or replacing the archived rnoaa package.
license: CC0-1.0
metadata:
  package: cran:readnoaa
  version: "0.2.2"
  checked: "2026-12-23"
  example: ran
---

Observations come back in metric units with lower-case columns (`tmax`, `prcp`). Normals come in Fahrenheit and inches, whatever you ask for, so convert them before comparing.

`noaa_nearby()` lists stations that may have closed; pass `element` and `active_since` to keep those that still record what you need. That check downloads a 36 MB inventory once. Some European stations with ids starting `UKE` have the wrong longitude sign at source, so check the location. NCEI connections can time out; retry before changing the code.

The GitHub README describes the development version. In 0.2.2 the station search argument is `element` (later `datatypes`), the helpers are `list_datasets()` and `clear_cache()`, and the tide and water functions are absent.

```r
# install.packages("readnoaa")
library(readnoaa)
df <- noaa_daily("USW00094728", "2024-01-01", "2024-01-31",
                 datatypes = c("TMAX", "TMIN", "PRCP"))           # degC, mm
nrm <- noaa_normals("USW00094728", "monthly",
                    datatypes = c("MLY-TAVG-NORMAL", "MLY-PRCP-NORMAL"))  # degF, inches
near <- noaa_nearby(51.17, -4.11, radius_km = 60,
                    element = "TMAX", active_since = 2025)
near[, c("station", "name", "distance_km")]
```

Docs: https://github.com/charlescoverdale/readnoaa
