---
name: zarr-jl
description: Zarr.jl, chunked array storage for Julia. Use when creating or reading Zarr arrays in Julia, writing Zarr format 3, or fixing code that broke after 0.11.
license: CC0-1.0
metadata:
  package: julia:Zarr
  version: "0.11.2"
  checked: "2026-12-23"
  example: ran
---

```julia
using Zarr

g = zgroup(DirectoryStore("t.zarr"), "", 3)       # 3 is the Zarr format; the default is 2
z = zcreate(Float32, g, "t2m", 20, 10, 48; chunks = (20, 10, 24), fill_value = -9999f0,
            dimension_names = ("lon", "lat", "time"), attrs = Dict("units" => "K"))
z[:, :, 1:24] .= 280f0

a = zopen("t.zarr")["t2m"]
a[1, 1, 1:2]
```

Julia arrays are column-major, so dimensions appear in the reverse order to Python: an array of (time, lat, lon) written by xarray opens here as (lon, lat, time). `dimension_names`, added to `zcreate` in 0.11.1, names the dimensions for xarray. Put the array in a group as above, because xarray cannot open a store that holds a single array at its root. Assign with `.=` on a slice to write whole chunks at once.

Version 0.11 split the package into ZarrCore plus separate packages for compressors and cloud stores. `using Zarr` still loads all of them, but internals moved: write `Zarr.ZarrCore.Metadata` where older code had `Zarr.Metadata`. The `lru` keyword was dropped in 0.10.2; use `cache` from DiskArrays.

Docs: https://juliaio.github.io/Zarr.jl/stable/
