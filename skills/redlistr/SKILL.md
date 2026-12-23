---
name: redlistr
description: redlistr, an R package for IUCN Red List of Ecosystems range and decline metrics. Use when computing AOO, EOO or area decline from ecosystem maps, or when porting redlistr 1.x code that used raster or sp.
license: CC0-1.0
metadata:
  package: cran:redlistr
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

CRAN went from 1.0.4 to 2.1.0, so all 2.0.0 changes arrive at once. Pass `terra::SpatRaster` or `sf` objects in a projected CRS. A layer with several ecosystem classes gives results for each; name the column with `names_from` for polygons.

`getAOO()` and `getEOO()` now return objects with `plot()` and `summary()` methods. AOO defaults to 10 km cells, the 1% rule and a jittered grid that keeps the smallest count for small ecosystems, which replaces the old `gridUncertainty()` functions. Areas are in km2, and `getArea()` returns a data frame.

`bundle()` returns AOO and EOO together. `getAreaChange()`, `getAreaTrend()` and `declineForecast()` compare maps. For Red List species data from the IUCN API, use the separate package rredlist.

```r
install.packages("redlistr")
library(redlistr)
f  <- function(x) terra::rast(system.file("extdata", x, package = "redlistr"))
r0 <- f("example_distribution_2000.tif"); r1 <- f("example_distribution_2017.tif")
bundle(r0)                            # AOO and EOO
getAreaChange(r0, r1)
getDeclineStats(getArea(r0)$area, getArea(r1)$area, year.t1 = 2000, year.t2 = 2017,
                methods = c("ARD", "PRD", "ARC"))
```

Docs: https://red-list-ecosystem.github.io/redlistr/
