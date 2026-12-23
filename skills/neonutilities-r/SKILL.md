---
name: neonutilities-r
description: neonUtilities, the R package for National Ecological Observatory Network (NEON) data. Use when downloading NEON field, sensor, eddy covariance or airborne data in R.
license: CC0-1.0
metadata:
  package: cran:neonUtilities
  version: "4.1.1"
  checked: "2026-12-23"
  example: read
---

Since June 2026 NEON refuses downloads without an API token. Version 4.0.0 added the new sign-in, and 4.0.1 fixed it for `byTileAOP()`. Create a free token in your neonscience.org account and pass it as `token =` to every download function.

`loadByProduct()` downloads, joins the monthly files and returns a named list of tables plus a variables file. In a script set `check.size = FALSE`, or it waits for you to approve the size. Dates are whole months, `"YYYY-MM"`. The default is the latest release. Recent months are provisional, so add `include.provisional = TRUE` to get them.

From 4.1.0 `stackEddy()` reads HDF5 files with `hdf5r`, so Bioconductor's `rhdf5` is not needed. `hor` and `ver` limit sensor downloads to chosen positions; use 4.1.1, which fixed them. `cloud.mode = TRUE` is for code running in the cloud.

```r
install.packages("neonUtilities")
library(neonUtilities)
birds <- loadByProduct(dpID = "DP1.10003.001", site = "ABBY",
                       startdate = "2021-05", enddate = "2021-06",
                       check.size = FALSE, token = Sys.getenv("NEON_TOKEN"))
names(birds)
```

Docs: https://www.neonscience.org/resources/learning-hub/tutorials/neondatastackr
