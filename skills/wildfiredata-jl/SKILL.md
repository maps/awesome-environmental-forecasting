---
name: wildfiredata-jl
description: WildfireData.jl, Julia access to US, Canadian and global wildfire data. Use when fetching fire perimeters, incidents, burn severity, hotspots or smoke from WFIGS, MTBS, FIRMS, LANDFIRE, CWFIS or HMS in Julia.
license: CC0-1.0
metadata:
  package: julia:WildfireData
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Each source is a module with the same functions: `datasets()`, `info()`, `fields()`, `count()`, `download()`, `download_file()` and `load_file()`. Modules are WFIGS, IRWIN, FPA_FOD, MTBS, FIRMS, LANDFIRE, FEDS, CWFIS, HMS, GWIS, EGP and RxCADRE.

Filters are ArcGIS SQL in `where`, and field names carry prefixes in WFIGS (`poly_GISAcres`, `attr_...`), so check `fields()` first. Downloads stop at the server's transfer limit with a warning; compare with `count()` and split the `where` clause if rows are missing.

```julia
# using Pkg; Pkg.add("WildfireData")
using WildfireData
WFIGS.datasets()
WFIGS.count(:current_perimeters, where = "poly_GISAcres > 1000")
fc = WFIGS.download(:current_perimeters; limit = 3)   # GeoJSON.FeatureCollection
propertynames(first(fc))
```

Areas are in acres and WFIGS date fields are epoch milliseconds. Only FIRMS needs a key: a free MAP_KEY in the environment variable `FIRMS_MAP_KEY`.

Docs: https://rallypointone.github.io/WildfireData.jl/stable/
