---
name: xbioclim
description: xbioclim, an R package that computes the 19 bioclimatic variables from monthly temperature and precipitation. Use when a species distribution model needs BIO01 to BIO19 from your own climate rasters or ERA5-Land.
license: CC0-1.0
metadata:
  package: cran:xbioclim
  version: "1.0.3"
  checked: "2026-12-23"
  example: ran
---

`bioclim_raster()` takes four `terra` rasters of 12 layers each, in the order mean, maximum and minimum temperature, then precipitation. The result has layers `bio01` to `bio19`. Pass `filename` to write large rasters to disk. `bioclim()` does the same for one pixel from vectors of 12.

BIO04 uses the population standard deviation, so it comes out about 4% below tools that use R's `sd()`. Compute training and projection layers with the same package. Temperatures keep the unit you give them. In `bioclim_raster()` a cell with any missing month is `NA` in every layer. `bioclim()` still returns the quarter variables (such as BIO08 and BIO16) from the months that remain, with no warning, so check its input for gaps.

For ERA5-Land, `era5_to_monthly()` turns hourly temperature in kelvin and precipitation in metres into the four monthly inputs. It returns kelvin unless `to_celsius = TRUE`. It sums the precipitation it is given, so convert ERA5-Land running totals to hourly amounts first.

```r
# install.packages(c("xbioclim", "terra"))
library(xbioclim); library(terra)
make <- function(v) {
  r <- rast(nrows = 4, ncols = 3, nlyrs = 12)
  setValues(r, matrix(rep(v, each = 12), 12, 12))
}
tas <- make(c(5, 7, 10, 14, 18, 22, 25, 24, 20, 15, 10, 6))
pr <- make(c(60, 55, 50, 40, 30, 15, 5, 10, 25, 45, 55, 65))
bio <- bioclim_raster(tas, tas + 5, tas - 5, pr)
bio[[c("bio01", "bio12")]][1]   # 14.67 °C, 455 mm
```

Docs: https://alrobles.github.io/xbioclim/
