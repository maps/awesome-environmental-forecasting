---
name: temporalmodelr
description: TemporalModelR, an R package for niche models that match each record to the predictors of its own year or season. Use when fitting time-explicit SDMs or finding where suitability rose or fell over time.
license: CC0-1.0
metadata:
  package: cran:TemporalModelR
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

Reach for TemporalModelR when occurrences span years and predictors change with them. It finds rasters by file name: in `variable_patterns`, write the time token in capitals (`forest_cover_YEAR`) and name the matching record columns in `time_cols`. Predictors without a token are treated as static.

The order is `raster_align()`, `spatiotemporal_rarefaction()`, `temporally_explicit_extraction()`, `scale_rasters()`, `spatiotemporal_partition()`, `generate_absences()`, a `build_temporal_*()` model (`glm`, `gam`, `rf`, `hv`), then `generate_spatiotemporal_predictions()`. Models are fitted on scaled values, so predict from the scaled raster folder. Since 0.3.0 `generate_absences()` also accepts your own absences through `user_absence_data`.

```r
install.packages("TemporalModelR")
library(TemporalModelR)
f <- function(...) system.file("extdata", ..., package = "TemporalModelR")
ext <- temporally_explicit_extraction(
  points_sp = f("points", "synthetic_occurrence_points.csv"), raster_dir = f("rasters_aligned"),
  variable_patterns = c(elevation = "elevation", forest_cover = "forest_cover_YEAR",
                        prseas = "prseas_YEAR_SEASON"),
  time_cols = c("year", "season"), xcol = "x", ycol = "y",
  points_crs = terra::crs(terra::rast(f("rasters_raw", "elevation.tif"))), output_dir = tempdir())
fit <- build_temporal_glm(tmr_partition, tmr_absences, create_plot = FALSE,
  model_formula = ~ elevation + forest_cover + prseas, time_cols = c("year", "season"))
```

Docs: https://cjhughes926.github.io/TemporalModelR/
