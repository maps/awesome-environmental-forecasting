---
name: rasters-jl
description: Rasters.jl, raster data in Julia. Use when reading, resampling, aggregating or extracting from GeoTIFF and NetCDF in Julia, or updating code written before 0.15.
license: CC0-1.0
metadata:
  package: julia:Rasters
  version: "0.15.0"
  checked: "2026-12-23"
  example: ran
---

Load a backend beside Rasters: `ArchGDAL` for GeoTIFF, `NCDatasets` for NetCDF. Without it the file will not open.

```julia
using Rasters, ArchGDAL, Statistics

dem = Raster("dem.tif"; lazy = true)
coarse = aggregate(mean, dem, 10)
wgs = resample(coarse; crs = EPSG(4326), method = :bilinear)
vals = extract(dem, [(105.0, 105.0), (505.0, 505.0)])
write("coarse.tif", coarse; force = true)
```

`lazy = true` leaves the data on disk until it is needed. `extract` returns named tuples holding the point and its value. `write` stops at an existing file unless you pass `force = true`.

Breaking changes in 0.15:

- `projectedindex` and `mappedindex` are now `projectedlookup` and `mappedlookup`; the old names are gone.
- `aggregate` and `disaggregate` treat coordinates consistently, so cell positions can shift from earlier results. Recompute saved outputs before comparing.
- `aggregate` with `mean` always returns floating point.
- DimensionalData 0.30 is required.

Docs: https://rafaqz.github.io/Rasters.jl/stable/
