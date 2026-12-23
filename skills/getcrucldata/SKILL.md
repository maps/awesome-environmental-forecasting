---
name: getcrucldata
description: getCRUCLdata, an R package that loads CRU CL 2.0, a global 10-minute grid of average monthly climate for 1961-1990. Use when you need a global climate normal in R, or when a script calls `get_CRU_stack()` or `get_CRU_df()`.
license: CC0-1.0
metadata:
  package: cran:getCRUCLdata
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 2.0.0 has two functions. `read_cru_rast()` returns a `terra` raster and `read_cru_dt()` a `data.table` with `lat`, `lon` and `month`. Each climate element is an argument that you switch on, and `x` reads a file you already downloaded.

Nothing is cached any more, so download the `.dat.gz` once and pass its path. Layer names depend on the request: one element gives `tmp_jan` to `tmp_dec`, several give `tmp_1` to `tmp_12`. Asking for `tmn` or `tmx` also returns the `tmp` and `dtr` layers they are calculated from, so select layers by name. Units are °C, mm per month and m/s. Values are 1961-1990 means and Antarctica is cropped out; use another source for a recent baseline.

```r
# install.packages("getCRUCLdata")
library(getCRUCLdata)
f <- file.path(tempdir(), "grid_10min_tmp.dat.gz")
download.file("https://crudata.uea.ac.uk/cru/data/hrg/tmc/grid_10min_tmp.dat.gz",
              f, mode = "wb")
tmp <- read_cru_rast(tmp = TRUE, x = f)        # 12 layers, 10 arc-minutes
dt <- read_cru_dt(tmp = TRUE, x = f)
ext <- read_cru_rast(tmn = TRUE, tmx = TRUE)   # downloads
tmx <- ext[[grep("^tmx", names(ext))]]
```

Docs: https://cran.r-project.org/package=getCRUCLdata
