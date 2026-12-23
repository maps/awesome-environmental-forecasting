---
name: connectivity
description: connectivity, a CSIRO R package for least-cost habitat connectivity over large rasters. Use when mapping connected habitat, protected-area connectedness (PARC) or climate resilience (BERI) from a condition raster.
license: CC0-1.0
metadata:
  package: cran:connectivity
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("connectivity")`. In Python the same algorithm is `pip install eco-connectivity`, imported as `connectivity`.

```r
library(connectivity); library(terra)
cond <- rast(system.file("extdata", "site_condition.tif", package = "connectivity"))
pa <- rast(system.file("extdata", "pa_proportion.tif", package = "connectivity"))
habitat <- connectedness(cond, lambdas = c(2, 20, 50), option = 3, n_threads = 2)
parc <- connectedness(cond, pa_file = pa, lambdas = c(2, 20, 50), n_threads = 2)
global(c(habitat, parc), "mean", na.rm = TRUE)
```

Name every argument after the first; a positional one is an error since 0.2.0. Condition must run from 0 to 1, or give a divisor in `scale`. Rasters must share one grid. `lambdas` are dispersal distances in kilometres. `option = 1` returns connectedness, `2` multiplies it by condition and `3`, the default, takes the square root of that product.

Version 0.2.0 crosses water and other NoData only where the gap is at most `crossing_width = 1` km, at `crossing_cost = 4`. Results near coasts and lakes differ from 0.1.0; pass `nodata_crossing = NULL` to reproduce them.

Docs: https://github.com/csiro/connectivity
