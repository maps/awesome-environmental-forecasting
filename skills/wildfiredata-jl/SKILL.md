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

Each source is a module. WFIGS, IRWIN, MTBS and EGP share `datasets()`, `info()`, `fields()`, `count()`, `download()`, `download_file()` and `load_file()`. The others differ: FEDS and CWFIS list `collections()`, FIRMS lists `sources()`, HMS downloads by date, FPA_FOD is a database you `query()`, LANDFIRE has `download_product()` and GWIS has `download_tile()`. The repository also has RxCADRE, which 0.1.1 does not include.

In the first four, filters are ArcGIS SQL in `where`, and field names carry prefixes in WFIGS (`poly_GISAcres`, `attr_...`), so check `fields()` first. Their downloads stop at the server's transfer limit with a printed warning, which `verbose = false` hides; compare with `count()` and split the `where` clause if rows are missing. `FEDS.download()` returns only 10 features unless you pass `limit`, without a warning, and `MTBS.fires()` and `FPA_FOD.fires()` stop at 1000.

```julia
# using Pkg; Pkg.add("WildfireData")
using WildfireData
WFIGS.datasets()
WFIGS.count(:current_perimeters, where = "poly_GISAcres > 1000")
fc = WFIGS.download(:current_perimeters; limit = 3)   # GeoJSON.FeatureCollection
propertynames(first(fc))
```

WFIGS areas are in acres and its date fields are epoch milliseconds. Only FIRMS needs a key: a free MAP_KEY in the environment variable `FIRMS_MAP_KEY`.

Docs: https://rallypointone.github.io/WildfireData.jl/stable/
