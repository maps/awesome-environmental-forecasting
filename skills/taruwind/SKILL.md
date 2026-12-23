---
name: taruwind
description: taruwind, an R package that adjusts ERA5 wind to a site for terrain and surface roughness. Use when you need hourly 10 m or 100 m wind speed at a point in hills or near a change in land cover.
license: CC0-1.0
metadata:
  package: cran:taruwind
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

`taruwind_downscale(lon = 29.02, lat = 41.02, period = c("2020-01-01", "2020-01-02"), roughness = "worldcover")` does everything from coordinates: it downloads ERA5, a 90 m elevation model and land cover. Name the arguments, because the first one is a table of sites. It needs a Climate Data Store key in `CDSAPIKEY` or `~/.cdsapirc`, plus `terra`, `ncdf4` and `Rarr`, which comes from Bioconductor: `BiocManager::install("Rarr")`. In its output, `wind_speed` is interpolated ERA5 and `taruwind_speed` is the downscaled value; `u` and `v` stay ERA5.

With your own grids, build a response once and apply it to any wind series, as below. Matrix rows run south to north, coordinates are projected metres, and roughness is a length in metres, so convert land-cover codes first. `source_z0` is the roughness behind the input wind.

The model assumes neutral air and leaves out flow separation and sea or valley breezes. The automatic depth works between 5° and 85° latitude. Check results against a station before you rely on them.

```r
# install.packages("taruwind")
library(taruwind)
xy <- seq(0, by = 90, length.out = 41)
hill <- outer(xy, xy, function(y, x)
  200 * exp(-((x - 1800)^2 + (y - 1800)^2) / 600^2))
z0 <- matrix(0.03, 41, 41)
resp <- taruwind_build(hill, z0, dx = 90, x0 = 0, y0 = 0,
                       x = 1800, y = 1800, depth = 900, source_z0 = 0.03)
taruwind_predict(resp, u = c(5, 0), v = c(0, 5))   # 7 m/s on the hilltop
```

Docs: https://cran.r-project.org/web/packages/taruwind/readme/README.html
