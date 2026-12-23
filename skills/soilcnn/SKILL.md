---
name: soilcnn
description: soilcnn, an R package that maps soil properties with convolutional networks over raster windows. Use when predicting a soil property from profiles and aligned rasters with spatial validation and intervals.
license: CC0-1.0
metadata:
  package: cran:soilcnn
  version: "0.1.0"
  checked: "2026-12-23"
  example: read
---

It needs the `torch` backend, installed once with `torch::install_torch()`, which has no Linux arm64 build. `model = "rf"` runs a random forest under the same folds as a baseline, and `dsm_train()` still needed `torch` for it in our test.

Rasters must be aligned GeoTIFFs in one folder. `points` is a file or a data frame with `profile_id`, `x`, `y` and the target; set `crs` for a data frame. `output_dir` is required in `dsm_train()`. Resampling comes from `spatial_cv()`, `knndm_cv()`, `region_cv()`, `holdout_cv()` or `random_cv()`. `dsm_final()` picks the simplest configuration within one standard error and refits it under several seeds; it accepts only CNN runs, so a random forest cannot go on to a map this way. Set `transform = "log1p"` in `dsm_prepare()` for skewed stocks; predictions are transformed back for you.

```r
library(soilcnn)
ex    <- example_landscape()          # small synthetic rasters and profiles
store <- dsm_prepare(points = ex$profiles, target = "soc_stock", crs = "EPSG:4326",
                     raster_dir = ex$raster_dir, windows = c(3, 9),
                     out_dir = "outputs", transform = "log1p")
data  <- dsm_load(store)
fit   <- dsm_train(data, model = "cnn", resampling = spatial_cv(k = 5),
                   tune_length = 30, n_seeds = 3, output_dir = "outputs/tuning")
final <- dsm_final(fit, seeds = 10)
map   <- dsm_predict(final, data)     # median, mean, intervals, area of applicability
```

Docs: https://moquedace.github.io/soilcnn/articles/soilcnn.html
