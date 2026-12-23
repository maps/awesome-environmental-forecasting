---
name: spatialdownscaling
description: SpatialDownscaling, an R package that trains UNet, SRDRN and BCSD models to refine gridded data. Use when learning a fine grid from paired coarse and fine arrays in R.
license: CC0-1.0
metadata:
  package: cran:SpatialDownscaling
  version: "0.1.2"
  checked: "2026-12-23"
  example: ran
---

Inputs are plain 3D arrays ordered `(x, y, time)`, coarse and fine, covering the same area and the same time steps. `bcsd()` is the statistical baseline and needs no Python, so fit it first. `unet()` and `srdrn()` run on Keras with TensorFlow and accept `time_points` for the temporal module; pass matching `time_points` to `predict()`.

Prepare Python yourself: point `RETICULATE_PYTHON` at an environment holding `tensorflow` and `keras` before loading the package. Automatic setup failed on Linux arm64, where it asks for a missing `tensorflow-cpu` wheel. `unet()` trains for 10 epochs by default (its help text says 100), which is too few; set `epochs` and compare the error with `bcsd()`.

```r
# install.packages("SpatialDownscaling")
library(SpatialDownscaling)
data(weather_italy)                              # x, y, variable, day
fine <- weather_italy[, , 2, ]                   # temperature
coarse <- fine[seq(1, 60, 2), seq(1, 60, 2), ]
base <- bcsd(coarse[, , 1:50], fine[, , 1:50])
p0 <- predict(base, coarse[, , 51:61])
net <- unet(coarse[, , 1:50], fine[, , 1:50], time_points = 1:50,
            filters = c(16, 32), initial_filters = 8, epochs = 100, batch_size = 16)
p1 <- predict(net, coarse[, , 51:61], time_points = 51:61)
mean(abs(p0 - fine[, , 51:61]), na.rm = TRUE)
```

Docs: https://cran.r-project.org/package=SpatialDownscaling
