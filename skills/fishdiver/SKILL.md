---
name: fishdiver
description: FishDiveR, an R package that groups days of depth-tag data into diving behaviours. Use when classifying vertical movement from archival depth records with wavelets, PCA and k-means.
license: CC0-1.0
metadata:
  package: cran:FishDiveR
  version: "1.3.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("FishDiveR")`. The steps pass results through files, so keep `output = TRUE` and give every call the same folder.

```r
options(rgl.useNULL = TRUE); library(FishDiveR)
csv <- system.file("extdata/data/data-Archive.csv", package = "FishDiveR"); out <- tempdir()
days <- import_tag_data(tag_ID = "data", tag_deploy_UTC = "2000-01-01 00:00:00", tag_release_UTC = "2000-01-11 23:59:00",
  archive = csv, date_time_col = 1, depth_col = 2, time_zone = "UTC", output = TRUE, output_folder = out)
w <- create_wavelet(days, tag_ID = "data", lower_period_mins = 30, upper_period_hours = 24, suboctaves = 12,
  output = TRUE, output_folder = out, plot_wavelet = FALSE, interactive_mode = FALSE)
create_wavelet_stats(w, tag_ID = "data", output = TRUE, output_folder = out)
create_depth_stats(days, tag_ID = "data", diel = FALSE, output = TRUE, output_folder = out)
pcs <- pca_results(pca_data("data", out), No_pcs = 3, plot_eigenvalues = FALSE, interactive_mode = FALSE)
km <- combine_data("data", out, pc_scores = pca_scores(pcs, plot_loadings = FALSE))
fit <- k_clustering(km, k = 3, output = FALSE)
```

Use a `time_zone` without daylight saving. Check timing with `sampling_report(days)`, choose `k` with `select_k()`, and shorten 1-second records with `thin_archive()` before the wavelet step. Each clustered row is one day, so a short record gives weak clusters. `create_wavelet()` lost its `allow_irregular_sampling` argument in this release.

Docs: https://calvinsbeale.github.io/FishDiveR/
