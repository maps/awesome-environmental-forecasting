---
name: weatheroz
description: weatherOz, an R client for Australian weather from SILO, Western Australia's DPIRD network, the Bureau of Meteorology and MET Norway forecasts. Use when getting Australian station, gridded or forecast weather in R.
license: CC0-1.0
metadata:
  package: cran:weatherOz
  version: "3.0.1"
  checked: "2026-12-23"
  example: read
---

Choose the function by source. `get_patched_point()` (station) and `get_data_drill()` (grid cell) read SILO and need only an email address as `api_key`. `get_dpird_summaries()` needs a DPIRD key, requested by form. `get_metno_daily_forecast()` needs an email. Bureau functions such as `get_precis_forecast()` need nothing. `get_key(service = "SILO")` explains where to store a key. In SILO, "patched" means gaps in the station record are filled by interpolation.

Version 3.0.0 returns DPIRD wind in wide form: one row per period, with columns such as `wind_avg_speed_3m` and `wind_avg_speed_10m` in place of a `wind_height` column. Scripts that filter on `wind_height` need rewriting. Agricultural bulletin functions are gone. Loading the package masks base `plot()`.

```r
# install.packages("weatherOz")
library(weatherOz)
near <- find_nearby_stations(longitude = 115.86, latitude = -31.95,
                             distance_km = 30, which_api = "silo")
wx <- get_patched_point(station_code = "009225", start_date = "2024-01-01",
                        end_date = "2024-01-31", api_key = Sys.getenv("SILO_API_KEY"))
fc <- get_metno_daily_forecast(latitude = -31.95, longitude = 115.86, days = 7,
                               api_key = Sys.getenv("METNO_API_KEY"))
town <- get_precis_forecast(state = "WA")
```

Docs: https://docs.ropensci.org/weatherOz/
