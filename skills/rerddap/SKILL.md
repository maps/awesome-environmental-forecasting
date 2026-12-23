---
name: rerddap
description: rerddap, an R client that searches ERDDAP servers and downloads gridded or tabular ocean and climate data. Use when pulling satellite, buoy or model data from an ERDDAP server in R.
license: CC0-1.0
metadata:
  package: cran:rerddap
  version: "1.3.1"
  checked: "2026-12-23"
  example: ran
---

Start with `info()`: it gives the exact dimension names, variables and ranges, and `griddap()` accepts the object itself. Every grid dimension takes two values, even for a single day or point. `tabledap()` takes its limits as quoted strings, such as `'time>=2024-07-01'`.

Since 1.3.0 `griddap()` can fetch Parquet with `fmt = "parquet"`, on servers running ERDDAP 2.25 or newer; the values are in `$data` either way. The size estimator added in 1.3.0 is not exported in 1.3.1, so call it with three colons. Treat its answer as rough: it counts the two days below as one. Files are cached in a temporary folder that goes when R closes; `cache_setup(full_path = "my_folder")` keeps them.

The project ships a fuller skill: https://github.com/ropensci/rerddap/blob/HEAD/inst/agentic-skills/SKILL.md

```r
library(rerddap)
out <- info("jplMURSST41")
rerddap:::estimate_griddap_size(out, time = c("2024-07-01", "2024-07-02"),
                                latitude = c(36.5, 36.7), longitude = c(-122.2, -122.0))
sst <- griddap(out, time = c("2024-07-01", "2024-07-02"), latitude = c(36.5, 36.7),
               longitude = c(-122.2, -122.0), fields = "analysed_sst", fmt = "parquet")
head(sst$data)
```

Docs: https://docs.ropensci.org/rerddap/
