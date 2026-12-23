---
name: flexsdm
description: flexsdm, an R package for full species distribution workflows. Use when you need spatial or environmental partitions, ensembles of small models or extrapolation checks, or when updating GitHub-era flexsdm scripts.
license: CC0-1.0
metadata:
  package: cran:flexsdm
  version: "1.4.2"
  checked: "2026-12-23"
  example: ran
---

flexsdm is on CRAN since October 2026, so `install.packages()` replaces the GitHub install. Results and calls can differ from older GitHub copies. Among other fixes, `sdm_directory()` stops unless you give `main_dir`; fitting functions no longer fix the random seed, so call `set.seed()` yourself; and `fit_raf()` and `tune_raf()` now use the `ntree` you set or tune. The kappa metric in `sdm_eval()` was also wrong before 1.4.1.

The `n_cores` argument of `sdm_predict()` exists only in the GitHub version.

Column names are passed as strings. Partition both presences and background the same way before `fit_max()`, which takes the background table in `background`. `sdm_predict()` returns a list with one `SpatRaster` per model, holding the continuous layer and one layer for each threshold.

```r
install.packages("flexsdm")
library(flexsdm)
env <- terra::rast(system.file("external/somevar.tif", package = "flexsdm"))
sp  <- sdm_extract(spp[spp$species == "sp3", ], x = "x", y = "y", env_layer = env)
set.seed(1)
sp  <- part_random(sp, pr_ab = "pr_ab", method = c(method = "kfold", folds = 5))
m   <- fit_glm(sp, response = "pr_ab", predictors = c("CFP_1", "CFP_2", "CFP_3", "CFP_4"),
               partition = ".part", thr = "max_sens_spec")
map <- sdm_predict(m, pred = env, thr = "max_sens_spec")
```

Docs: https://sjevelazco.github.io/flexsdm/
