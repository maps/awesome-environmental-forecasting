---
name: icesat2vegr
description: ICESat2VegR, an R package that finds, reads and grids ICESat-2 ATL03 and ATL08 data for terrain and canopy height. Use when you need satellite lidar canopy heights in R, tabular or gridded.
license: CC0-1.0
metadata:
  package: cran:ICESat2VegR
  version: "0.0.6"
  checked: "2026-12-23"
  example: ran
---

Pass `version = "007"` to `ATLAS_dataFinder()`. Its default is still "006", which NASA's catalogue no longer holds, so the default finds nothing. Searching and downloading run in R alone. Python is needed only for reading granules straight from the cloud (`cloud_computing = TRUE`) and for Earth Engine; for those, run `ICESat2VegR_configure()` once. Downloads need a free Earthdata login, and `ATLAS_dataDownload()` writes your password as plain text to `.netrc` in the output folder, so keep that file out of version control.

`ATL08_read()` opens one granule, so use `lapply()` over files. Missing heights are stored as about 3.4e38; filter them before any summary, as below.
```r
library(ICESat2VegR)
granules <- ATLAS_dataFinder("ATL08", -96, 40, -95.5, 40.5, version = "007",
                             daterange = c("2022-05-01", "2022-05-20"))
# needs Earthdata login: ATLAS_dataDownload(granules, "icesat2")

h5  <- ATL08_read(list.files("icesat2", "ATL08.*h5$", full.names = TRUE)[1])
seg <- ATL08_seg_attributes_dt(h5, attributes = c("h_canopy", "h_te_mean", "night_flag"))
seg <- seg[h_canopy < 100 & h_te_mean < 20000]
grid   <- ATL08_seg_attributes_dt_gridStat(seg, func = mean(h_canopy), res = 0.02)
points <- to_vect(seg)
close(h5)
```

Docs: https://github.com/carlos-alberto-silva/ICESat2VegR
