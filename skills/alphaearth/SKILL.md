---
name: alphaearth
description: alphaearth, an R package that finds and fetches AlphaEarth satellite embeddings. Use when downloading or streaming the annual 10 m tiles in R, or passing them to sits or stars.
license: CC0-1.0
metadata:
  package: github:spatial-tools/alphaearth
  version: "0.1.1"
  checked: "2026-12-23"
  example: read
---

The data come from the free Source Cooperative copy, so no Earth Engine account is needed. `index()` downloads about 540 MB once and keeps it in a local DuckDB file.

```r
# remotes::install_github("spatial-tools/alphaearth")
alphaearth::index()
tiles <- alphaearth::search(
  roi = c(xmin = -4.25, ymin = 51.10, xmax = -4.24, ymax = 51.11),
  start_date = "2024-01-01", end_date = "2025-12-31")

# read through the top-down VRTs, so that cropping works
Sys.setenv(AWS_NO_SIGN_REQUEST = "YES", AWS_REGION = "us-west-2")
tiles$vsicurl <- sub("tiff$", "vrt", tiles$vsicurl)
files <- alphaearth::download(tiles, output_dir = "embeddings", bands = c("A00", "A01"),
  roi = c(xmin = -4.25, ymin = 51.10, xmax = -4.24, ymax = 51.11))
```

The published GeoTIFFs are stored bottom-up. With version 0.1.1 and GDAL 3.8, passing `roi` on them fails with "negative width and/or height"; the `sub()` line above avoids it. Without `roi`, each tile is 8192 by 8192 pixels with 64 bands.

Values stay as signed 8-bit integers. Decode them with `sign(v) * (v / 127.5)^2`, treating -128 as missing, or pass the raster to `aeflab::embedding_matrix(r, raw = TRUE)`. `as_cube(tiles, to = "stars")` and `as_vrt()` stream without downloading. Call functions with `alphaearth::`, because `search` and `download` are common names.

Docs: https://github.com/spatial-tools/alphaearth
