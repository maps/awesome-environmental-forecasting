---
name: pecan
description: PEcAn, an R workflow that runs ecosystem models such as SIPNET and ED2 with parameter and input ensembles. Use when you run those models from pecan.xml, analyse uncertainty or assimilate data.
license: CC0-1.0
metadata:
  package: github:PecanProject/pecan
  version: "1.10.0"
  checked: "2026-12-23"
  example: read
---

PEcAn is about fifty R packages driven by one settings file, `pecan.xml`. Install from R-universe with CRAN listed as well; the PEcAn repository alone lacks about 70 dependencies. R-universe serves the development build (1.10.0.9000 on this date), so check out tag `v1.10.0` or use Docker for the release. Ecosystem model binaries are separate downloads.

Set `settings$database <- NULL` to run without the BETYdb database. Since 1.10.0 the `met2model.*` functions write no `.nc.var` lists; take variable names from the netCDF file, or call `PEcAn.utils::nc_write_vars()`. `download.ERA5_cds` now goes through the R package ecmwfr.

```r
options(repos = c(pecanproject = "https://pecanproject.r-universe.dev",
                  CRAN = "https://cloud.r-project.org"))
install.packages("PEcAn.all")
library(PEcAn.all)
settings <- PEcAn.settings::read.settings("pecan.xml")
settings <- PEcAn.settings::prepare.settings(settings)
dir.create(settings$outdir, recursive = TRUE, showWarnings = FALSE)
settings$database <- NULL
settings <- PEcAn.workflow::runModule.run.write.configs(settings)
PEcAn.workflow::runModule_start_model_runs(settings)
```

A worked `pecan.xml` is in `documentation/tutorials/Demo_1_Basic_Run` of the repository.

Docs: https://pecanproject.github.io/pecan-documentation/develop/r-universe.html
