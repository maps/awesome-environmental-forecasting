---
name: duckh3
description: duckh3, H3 grid functions for DuckDB tables in R. Use when indexing or counting large point tables by H3 hexagon with dplyr, without loading them into memory.
license: CC0-1.0
metadata:
  package: cran:duckh3
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

```r
library(duckh3)
library(dplyr)
conn <- ddbh3_default_conn()
pts <- data.frame(lon = c(-3.19, -3.20, -4.1), lat = c(55.95, 55.94, 51.1))
DBI::dbWriteTable(conn, "pts", pts, overwrite = TRUE)

cells <- tbl(conn, "pts") |>
  mutate(h3 = ddbh3_lonlat_to_h3(lon, lat, 6L)) |>
  count(h3)
hex <- ddbh3_h3_to_spatial(cells, h3 = "h3", mode = "sf")
```

Coordinates are longitude then latitude in EPSG:4326. Inside `mutate()` the functions are DuckDB macros, so they work only on lazy tables from `tbl()`; they fail on a data frame. Call `ddbh3_lonlat_to_h3(pts, resolution = 7)` on the whole table instead and it returns a lazy table with a new column `h3string`. `ddbh3_h3_to_spatial()` looks for that name, so pass `h3 =` when yours differs. Finish with `collect()`, or `mode = "sf"` as above, to bring results into R.

Since 0.3.0 `resolution` has no default and the package needs duckdb 2.0.0 or newer. H3 cells differ in area by latitude, so divide by cell area before comparing densities.

Docs: https://cidree.github.io/duckh3/
