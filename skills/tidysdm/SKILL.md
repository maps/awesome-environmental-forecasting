---
name: tidysdm
description: tidysdm, an R package for species distribution models in tidymodels. Use when building SDM ensembles with spatial cross-validation, or when thresholds, Boyce or niche overlap differ from tidysdm 1.0.
license: CC0-1.0
metadata:
  package: cran:tidysdm
  version: "1.1.0"
  checked: "2026-12-23"
  example: ran
---

Version 1.1.0 changes results. `tss_max()`, `kap_max()` and `calib_class_thresh()` now find exact thresholds; Warren's I in `niche_overlap()` uses the corrected formula; `boyce_cont()` gives `NA` when fewer than 3 distinct windows remain; ensemble medians and weighted means are corrected. Recompute old values before comparing them.

In `spatial_initial_split()` the testing share is now `prop_test`; `prop` is deprecated. `sdm_spec_glm(quadratic = TRUE)` fits a quadratic GLM inside a shared workflow set.

Tune with `control = control_ensemble_grid()`, otherwise `add_member()` stops because the workflow was not saved.

```r
install.packages("tidysdm")
library(tidysdm)
clim <- terra::readRDS(system.file("extdata/lacerta_climate_present_10m.rds", package = "tidysdm"))
d <- sf::st_as_sf(lacerta, coords = c("longitude", "latitude"), crs = 4326) |> thin_by_cell(clim[[1]]) |>
  sample_pseudoabs(raster = clim[[1]], n = 300, method = c("dist_min", km2m(70)))
d <- bind_cols(d, terra::extract(clim[[c("bio05", "bio13")]], d, ID = FALSE)) |> drop_na()
res <- workflow_set(list(all = recipe(d, class ~ .)),
                    list(glm = sdm_spec_glm(), quad = sdm_spec_glm(quadratic = TRUE))) |>
  workflow_map("tune_grid", resamples = spatial_block_cv(d, v = 3), grid = 2,
               metrics = sdm_metric_set(), control = control_ensemble_grid())
ens <- simple_ensemble() |> add_member(res, metric = "boyce_cont")
map <- predict_raster(ens, clim)
```

Docs: https://evolecolgroup.github.io/tidysdm/
