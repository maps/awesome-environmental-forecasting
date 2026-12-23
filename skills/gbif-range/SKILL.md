---
name: gbif-range
description: gbif.range, an R package that builds range maps from GBIF records and ecoregions. Use when a species has no expert range map, or when downloading many GBIF records without credentials.
license: CC0-1.0
metadata:
  package: cran:gbif.range
  version: "1.9.2"
  checked: "2026-12-23"
  example: ran
---

Reach for gbif.range over `rgbif::occ_search()` when a species has more than 100,000 records: `get_gbif()` tiles the query, needs no GBIF account and filters as it goes. It then clips clusters of points to the ecoregions they fall in, which gives a range without fitting an SDM.

The default filters are strict. Preserved specimens are left out of `basis`, duplicates and absences are removed, and so are records whose stated uncertainty exceeds half of `grain` (100 km by default, so 50 km) or whose coordinates are whole degrees. Records with no stated uncertainty stay. Add `"PRESERVED_SPECIMEN"` to `basis` for plants or historical ranges.

`get_range()` returns an object whose map is in `rangeOutput`, as a `SpatVector` unless you set `format`. `read_ecoreg()` downloads about 50 MB for `eco_terra`. For a citable DOI, call `get_doi()`, which does need a GBIF login.

```r
install.packages("gbif.range")
library(gbif.range)
obs <- get_gbif(sp_name = "Ailuropoda melanoleuca")
eco <- read_ecoreg(ecoreg_name = "eco_terra", save_dir = tempdir())
rng <- get_range(occ_coord = obs, ecoreg = eco, ecoreg_name = "ECO_NAME", format = "SpatRaster")
terra::plot(rng$rangeOutput)
```

Docs: https://8ginette8.github.io/gbif.range/
