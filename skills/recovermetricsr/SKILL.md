---
name: recovermetricsr
description: RecoverMetricsR, an R package that computes vegetation recovery metrics after fire from yearly spectral-index rasters. Use when mapping recovery time, recovery rate or disturbance size from annual NBR or NDVI.
license: CC0-1.0
metadata:
  package: cran:RecoverMetricsR
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Input is one `terra` raster with a layer per year and a `years` vector in increasing order. The index must fall at disturbance and rise with recovery, as NBR and NDVI do. The baseline is the mean of the `pre_window` layers before `event_year` (default 2).

`compute_recovery_metrics()` sets values outside `clamp_ranges` to `NA`. Those ranges suit NBR stored as fractions, so pass `clamp = FALSE` or your own ranges for integer-scaled data. `compute_recovery_time()` counts years since the event to reach `proportion` of the baseline (default 0.8), and pixels that never get there are `NA`, so report their share. The target is a share of the pre-fire value itself, so a pixel that lost under 20% counts as recovered after one year. `compute_recovery_time_uncertainty()` gives the spread in years between the 70%, 80% and 90% thresholds, which is no statistical interval. It skips thresholds a pixel never reached, so a pixel that reached only 70% gets a spread of 0 and `classify_recovery_typology()` calls it "stable".

```r
library(terra); library(RecoverMetricsR)
yrs <- 2016:2023
r <- rast(nrows = 10, ncols = 10, nlyrs = 8, crs = "EPSG:32632", extent = ext(0, 300, 0, 300))
values(r) <- rep(c(.60, .61, .20, .35, .42, .50, .56, .58), each = 100) + rnorm(800, 0, .01)
m   <- compute_recovery_metrics(r, years = yrs, event_year = 2018)
ttr <- compute_recovery_time(r, years = yrs, event_year = 2018, proportion = 0.8)
rng <- compute_recovery_time_uncertainty(r, years = yrs, event_year = 2018)
classify_recovery_typology(rng, plot_map = FALSE)$Stats
```

Docs: https://cran.r-project.org/package=RecoverMetricsR
