---
name: sptrends
description: sptrends, an R package for pixelwise trend tests on raster time series. Use when mapping greening, warming or other trends and correcting for autocorrelation and false discoveries across pixels.
license: CC0-1.0
metadata:
  package: cran:sptrends
  version: "1.6.3"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("sptrends")`. `workflow_tst()` runs prewhitening, the Contextual Mann-Kendall test, Theil-Sen slopes and false discovery control in one call on a terra raster with one layer per time step.

```r
library(sptrends)
r <- read_ordered_stack(example_data("vhp_ndvi"))
r <- terra::crop(r, terra::ext(r) / 8)
res <- workflow_tst(r, report = FALSE, verbose = FALSE)
res
plot(res)
```

Supply annual layers or remove the seasonal cycle first with `compute_anomalies(x, cycle_type = "monthly", start_position = 8)`, where 8 means the first layer is August. It groups layers by position and ignores their dates. Pass the `$anomalies` element on.

`workflow_tst()` controls false discoveries with the adaptive BKY method, while a direct call to `fdr_correction()` returns both BH and BKY results unless you set `method`. `workflow_rta()` skips prewhitening and uses BH. Each step is also available alone: `prewhiten()`, `trend_test()`, `slope_estimator()`. All rasters are held in memory, so try a crop before a large stack.

Docs: https://olive-r.github.io/sptrends/
