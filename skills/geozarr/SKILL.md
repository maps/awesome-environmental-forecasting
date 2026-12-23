---
name: geozarr
description: geozarr for R, adds coordinates and a CRS to Zarr arrays with the GeoZarr conventions. Use when writing or subsetting georeferenced Zarr stores in R.
license: CC0-1.0
metadata:
  package: cran:geozarr
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

geozarr builds on the R package zarr and loads it. Opening a store with `open_zarr()` returns georeferenced arrays once geozarr is attached.

```r
library(geozarr)
z <- create_zarr(tempfile(fileext = ".zarr"))
arr <- create_geozarr_array("t2m", z[["/"]], data_type = "float32",
  axes = list(x = list(coordinates = 0:9 * 1000, abbreviation = "X"),
              y = list(coordinates = 7:0 * 1000, abbreviation = "Y")),
  crs = list(spatial = list(code = "EPSG:32633")))
arr[1:10, 1:8] <- matrix(runif(80), 10, 8)     # give every index range
s <- arr$subset(x = c(1000, 4000), y = c(1000, 4000))   # by coordinate value
```

`create_geozarr_array()` takes the CRS as a nested list, new in 0.4.0. `as_geozarr()` converts an R array in one call and reads coordinates from named `dimnames`, but has no CRS argument.

The coordinates choose the encoding. Regular X and Y with Y decreasing, and at most one band or class axis, use the compact `spatial` convention. Anything with time, height or irregular spacing uses `cs`, a convention from the same developers. The package is marked experimental.

Docs: https://github.com/R-CF/geozarr
