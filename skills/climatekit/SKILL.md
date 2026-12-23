---
name: climatekit
description: climatekit, an R package computing ETCCDI, heatwave, drought, growing-season and comfort indices from daily station vectors. Use when you need climate indices in R as tidy data frames, for example in place of climdex.pcic.
license: CC0-1.0
metadata:
  package: cran:climatekit
  version: "0.2.4"
  checked: "2026-12-23"
  example: ran
---

Functions take plain vectors plus `dates` and return a data frame with `value`, `index` and `unit`, and a `period` or `date` column. Temperatures are in °C and rain in mm. `ck_etccdi_27()` maps each ETCCDI code to its function.

Percentile indices (`ck_tx90p()`, `ck_hwf()` and similar) use 1961-1990 by default. A record with no days in that period stops with an error, but one that starts in 1970 is scored against 1970-1990 with no warning, so pass `ref_start` and `ref_end`. In 0.2.4 `ck_spi()` and `ck_spei()` need complete daily data: a missing day makes that month and every window containing it `NA`. Two results in the CRAN version are corrected only in the development version: `ck_total_precip()`, `ck_r95p()` and `ck_r99p()` count missing days as dry, and `ck_growing_season()` with a negative `lat` cuts Southern Hemisphere seasons short.

```r
# install.packages("climatekit")
library(climatekit)
dates <- seq(as.Date("1991-01-01"), as.Date("2020-12-31"), by = "day")
set.seed(1); doy <- as.integer(format(dates, "%j")); n <- length(dates)
tmin <- 5 - 9 * cos(2 * pi * (doy - 15) / 365.25) + rnorm(n, 0, 3)
tmax <- tmin + 8 + rnorm(n)
prcp <- rbinom(n, 1, 0.35) * rgamma(n, 0.8, scale = 7)
ck_frost_days(tmin, dates, period = "annual")
pet <- ck_pet(tmin, tmax, lat = 51, dates = dates)
ck_spei(prcp, pet$value, dates, scale = 3)
ck_tx90p(tmax, dates, ref_start = 1991, ref_end = 2020)
```

Docs: https://github.com/charlescoverdale/climatekit
