---
name: worldmet
description: worldmet, an R package that imports NOAA hourly and daily station weather (GHCN and the older ISD). Use when getting surface weather for a site in R, for openair or model input, or replacing `importNOAA()`.
license: CC0-1.0
metadata:
  package: cran:worldmet
  version: "1.2.0"
  checked: "2026-12-23"
  example: ran
---

Use the GHCN functions: `import_ghcn_stations()` to find a site and `import_ghcn_hourly()` to load it. The station list includes closed sites, for which a recent year returns `NULL` with a warning, so try the next nearest. NOAA has replaced the ISD with GHCN-hourly, so the ISD functions suit older years only. Station codes differ between the two: GHCN uses ids such as `UKI0000EGLL`, ISD uses `037720-99999`.

The 1.0 names replace `getMeta()` with `import_isd_stations()`, `importNOAA()` with `import_isd_hourly()` and `exportADMS()` with `write_adms()`; the old ones warn in 1.2.0. Search arguments are `lat` and `lng`. Results are hourly means padded to a full year with `NA`; `hourly = FALSE` gives the raw reports. Columns are `ws` (m/s), `wd`, `air_temp` (°C), `rh` and `precip`. Set `year`, or every year is downloaded.

```r
# install.packages("worldmet")
library(worldmet)
sites <- import_ghcn_stations(lat = 51.17, lng = -4.11, n_max = 3)
sites[, c("id", "name", "distance")]
met <- import_ghcn_hourly("UKI0000EGLL", year = 2024)
met[1:3, c("date", "ws", "wd", "air_temp", "rh", "precip")]
raw <- import_ghcn_hourly("UKI0000EGLL", year = 2024, hourly = FALSE)
```

Docs: https://openair-project.github.io/worldmet/
