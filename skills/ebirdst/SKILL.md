---
name: ebirdst
description: ebirdst, the R package for eBird Status and Trends rasters, ranges and trends. Use when you need modelled bird abundance, occurrence, range polygons or population trends for a species.
license: CC0-1.0
metadata:
  package: cran:ebirdst
  version: "4.2023.0"
  checked: "2026-12-23"
  example: ran
---

Since 4.2023.0 the `load_*()` functions download what they need, so call `load_raster()`, `load_ranges()` or `load_trends()` directly and skip `ebirdst_download_status()`. `ebirdst_data_inventory()` lists the files on disk and `ebirdst_delete()` removes them.

The version number carries the data year. This release serves 2023 Status data and 2022 Trends data. Check `ebirdst_runs` for each species' seasons, quality ratings and `has_trends` before you use a map.

Real species need a free access key from https://ebird.org/st/request, saved once with `set_ebirdst_access_key()`. Keys expire after six months. The species `"yebsap-example"` needs no key and is good for testing. Ask for `resolution = "27km"` while you test, because the 3 km weekly files are large.

```r
install.packages("ebirdst")
library(ebirdst)
# set_ebirdst_access_key("YOUR_KEY")   # needed for real species
abd <- load_raster("yebsap-example", product = "abundance",
                   period = "seasonal", metric = "mean", resolution = "27km")
abd[["breeding"]]                       # terra SpatRaster, Equal Earth
trends <- load_trends("yebsap-example") # one row per 27 km cell
```

Docs: https://ebird.github.io/ebirdst/
