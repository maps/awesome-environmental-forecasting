---
name: windscape
description: windscape, an R package for landscape connectivity by wind. Use when mapping where wind carries pollen, seeds, spores or insects from a site, or measuring directional wind connectivity between sites.
license: CC0-1.0
metadata:
  package: cran:windscape
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("windscape")`. Version 2 rebuilt the interface, so older GitHub code needs rewriting.

```r
library(windscape)   # loads terra
rose <- windscape_example("wind_rose")
site <- cbind(-105, 40)
hours <- least_cost(rose, site, direction = "downwind")
fall <- random_walk(rose, site, mode = "stream", direction = "downwind", half_life = 100)$deposition
sites <- rbind(c(-105, 40), c(-100, 38), c(-95, 42))
pairwise_least_cost(rose, sites)   # hours; the matrix is not symmetric
```

For your own region, `files <- download_wind_data("era5", xlim =, ylim =, years =, dir =)` fetches hourly winds from NCAR without an account and needs ncdf4; then call `wind_rose(wind_series(files))`. Set `dir`, since the default is a temporary folder that R deletes when it closes. Travel times are hours only with `trans = 1` and winds in m/s. Grids must be longitude and latitude with near-square cells.

`least_cost()` replaces `least_cost_surface()`, `pairwise_least_cost()` replaces `least_cost_distance()` and `vrcd()`, and `download_wind_data()` replaces `cfsr_dl()`. A `wind_rose` cannot go through terra's `aggregate()` or `project()`; use `downscale()`, or regrid the wind series first.

Docs: https://matthewkling.github.io/windscape/
