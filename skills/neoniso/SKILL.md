---
name: neoniso
description: NEONiso, an R package that calibrates NEON atmospheric carbon and water isotope data from the eddy covariance bundle. Use when working with isoCo2 or isoH2o files from NEON product DP4.00200.001.
license: CC0-1.0
metadata:
  package: cran:NEONiso
  version: "0.9.0"
  checked: "2026-12-23"
  example: ran
---

Recalibrate every file with one version before comparing sites or years, because 0.9.0 changed results. Water values outside every calibration period are now `NA`, where earlier versions left raw readings in the calibrated columns. `force_cal_to_beginning` and `force_cal_to_end`, which stretch the nearest calibration over those gaps, had no effect before 0.9.0. They now work, and default to `TRUE` for carbon and `FALSE` for water.

Name the carbon method: `method = "gainoffset"` or `"linreg"`. The default, "Bowling_2003", is a deprecated name for `"gainoffset"`. The `_bymonth` functions are gone. `calibrate_water()` is experimental and not exported in 0.9.0, so call it as `NEONiso:::calibrate_water()` and give it all files for a site at once. An HDF5 package is needed too: `hdf5r` or `rhdf5`. Output goes to a new HDF5 file that `neonUtilities::stackEddy()` can read.

```r
install.packages(c("NEONiso", "hdf5r"))
library(NEONiso)
f <- system.file("extdata", "NEON.D15.ONAQ.DP4.00200.001.nsae.2019-05.basic.packed.h5",
                 package = "NEONiso")
calibrate_carbon(inname = f, outname = "ONAQ_2019-05_calibrated.h5",
                 site = "ONAQ", method = "gainoffset")
```

Docs: https://github.com/lanl/NEONiso
