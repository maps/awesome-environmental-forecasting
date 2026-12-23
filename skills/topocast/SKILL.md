---
name: topocast
description: topocast, an R package that downscales coarse climate rasters onto a fine elevation model by moving-window regression. Use when sharpening gridded precipitation or temperature with terrain, or predicting it at station points.
license: CC0-1.0
metadata:
  package: cran:topocast
  version: "0.0.5"
  checked: "2026-12-23"
  example: ran
---

`topocast()` takes a formula of layer names. The response comes from `data` (coarse) and the predictors from `onto` (fine); a predictor missing from `data` is averaged from `onto` when `onto` is a raster. With points in `onto`, put every predictor in `data`. Name the layers first, and add derived layers such as `log(elev)` yourself, because the formula accepts bare names joined by `+` only.

`radius` counts coarse cells and has no default. For a time series, fit the baseline and pass the periods as `anomaly`, with `type = "ratio"` for precipitation or `"additive"` for temperature. Results can exceed the coarse range on high terrain; `clamp = TRUE` limits them, though with `anomaly` it limits only the baseline, so single periods can still go beyond it. `diagnostics = TRUE` adds local `r.squared`, `residual.sd` and `n.valid`, which show where terrain explains the field. Set `threads = 1` inside parallel workers.

```r
# install.packages("topocast")
library(terra); library(topocast)
dem <- rast(nrows = 180, ncols = 180, xmin = 0, xmax = 18000,
            ymin = 0, ymax = 18000, crs = "EPSG:32632")
xy <- crds(dem)
dem <- setValues(dem, 1300 + 700 * sin(xy[, 1] / 2700) + 500 * cos(xy[, 2] / 2200))
names(dem) <- "elev"
prec <- 1100 - 0.24 * aggregate(dem, 12); names(prec) <- "prec"
fine <- topocast(prec ~ elev, data = prec, onto = dem, radius = 5, diagnostics = TRUE)
months <- c(prec * 0.8, prec * 1.2); names(months) <- c("jan", "feb")
series <- topocast(prec ~ elev, data = prec, onto = dem, radius = 5,
                   anomaly = months, type = "ratio")
```

Docs: https://gillescolling.com/topocast/
