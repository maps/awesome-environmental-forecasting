---
name: openaq
description: openaq, the official R client for OpenAQ air-quality measurements worldwide. Use when fetching PM2.5, ozone or other pollutant readings from monitoring stations in R through version 3 of the API.
license: CC0-1.0
metadata:
  package: cran:openaq
  version: "1.1.0"
  checked: "2026-12-23"
  example: read
---

It needs a free API key from explore.openaq.org, stored as `OPENAQ_API_KEY` or set with `set_api_key()`. Versions 1 and 2 of the API are closed, so older code that asks for measurements by city or country does not carry over.

Measurements belong to sensors, so work in three steps: find locations, list a location's sensors, then ask for one sensor's measurements. Numeric ids select things: pollutant 2 is PM2.5. `radius` is in metres. In `list_sensor_measurements()`, `data` sets the averaging interval; `datetime_from` and `datetime_to` take `POSIXct` for "measurements" and "hours", and `Date` for "days" and longer. Results come one page at a time, so raise `limit` or loop over `page`. In 1.1.0 waiting on rate limits is automatic and the `rate_limit` argument is gone.

```r
library(openaq)
places <- list_locations(parameters_id = 2, radius = 10000,
                         coordinates = c(latitude = -18.90848, longitude = 47.53751))
sensors <- list_location_sensors(places$id[1])
pm25 <- sensors$id[sensors$parameters_id == 2]        # a site has one sensor per pollutant
daily <- list_sensor_measurements(pm25[1], data = "days",
                                  datetime_from = as.Date("2024-06-01"),
                                  datetime_to = as.Date("2024-06-30"), limit = 100)
```

Docs: https://openaq.github.io/openaq-r/articles/openaq.html
