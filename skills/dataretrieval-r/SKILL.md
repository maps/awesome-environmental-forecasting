---
name: dataretrieval-r
description: dataRetrieval for R, which downloads USGS streamflow, groundwater and water-quality data. Use when fetching gauge records in R or replacing readNWISdv, readNWISuv and other readNWIS calls.
license: CC0-1.0
metadata:
  package: cran:dataRetrieval
  version: "2.7.29"
  checked: "2026-12-23"
  example: ran
---

Since 2.7.27 every `readNWIS*()` function stops with an error, and USGS takes the servers offline on 22 February 2027. Use `read_waterdata_daily()` for `readNWISdv()`, `read_waterdata_continuous()` for `readNWISuv()`, `read_waterdata_monitoring_location()` for `readNWISsite()` and `read_waterdata_peaks()` for `readNWISpeak()`. Water Quality Portal calls such as `readWQPdata()` stay.

Site numbers carry an agency prefix, "USGS-05427718". Give `time` as character dates, `Date` or `POSIXct`; plain numbers raise an error, and `NA` leaves one end open. `read_waterdata_continuous()` returns only the latest year when you leave `time` out, and one request can cover at most three years. Results are a long `sf` table with `time`, `value`, `unit_of_measure` and `approval_status`, so the old `X_00060_00003` columns are gone. No login is needed; a free key in the environment variable `API_USGS_PAT` raises the rate limit.

```r
install.packages("dataRetrieval")
library(dataRetrieval)
flow <- read_waterdata_daily(
  monitoring_location_id = "USGS-05427718",
  parameter_code = "00060",      # discharge, ft^3/s
  statistic_id = "00003",        # daily mean
  time = c("2024-10-01", "2024-10-10")
)
plot(flow$time, flow$value, type = "l")
```

Docs: https://doi-usgs.github.io/dataRetrieval/articles/read_waterdata_functions.html
