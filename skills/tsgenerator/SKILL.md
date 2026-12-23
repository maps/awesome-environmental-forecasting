---
name: tsgenerator
description: TSGenerator, an R package that downloads Copernicus HR-VPP phenology and productivity rasters and extracts polygon time series. Use when you need 10 m vegetation series or season dates in Europe.
license: CC0-1.0
metadata:
  package: cran:TSGenerator
  version: "2.0.1"
  checked: "2026-12-23"
  example: ran
---

Downloads go through WEkEO, so `download_st()` and `download_vpp()` need a free WEkEO account, given once with `hda_client(username, password, save_credentials = TRUE)`. Pass `download = FALSE` to preview matches first. Extraction and quality steps work offline on files you already have.

Use the 2.x names: `extract_ts()` for seasonal trajectories, `extract_vpp()` for season parameters (it decodes dates and scaling per product), and `assess_ts_quality()` for gaps. In `extract_ts()`, `scale_factor` is a divisor and defaults to 1, so check whether your rasters still hold scaled integers. Downloads of all products land together in `output_dir`, and a folder given to `extract_ts()` is read whole, quality flags included, so pick the files by name. Product quality flags are separate: apply `mask_quality(x, quality, type = "ST")` before extraction.

```r
library(TSGenerator)
# needs a WEkEO login:
# download_st(start = "2020-04-01", end = "2020-04-30", tile_id = "30TXM",
#             product = c("PPI", "QFLAG"), output_dir = "HRVPP_ST")

parcels <- sf::st_read("parcels.gpkg")
ppi <- list.files("HRVPP_ST", pattern = "PPI.*\\.tif$", full.names = TRUE)
ts <- extract_ts(ppi, polygons = parcels,
                 id_col = "Parcel_ID", fun = "median")   # ID, Date, Layer, Value
assess_ts_quality(ts, expected_step = 10)
```

Docs: https://github.com/avalero92/TSGenerator
