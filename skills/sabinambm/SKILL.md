---
name: sabinambm
description: sabinaMBM, an R package for Bayesian species distribution models that join global and regional data with INLA. Use when a regional SDM would miss part of the niche and broad-scale records can inform it.
license: CC0-1.0
metadata:
  package: github:JMoralBa/sabinaMBM
  version: "1.0.0"
  checked: "2026-12-23"
  example: read
---

Reach for sabinaMBM when the study region holds only part of a species' climate range. It fits global and regional data together and carries uncertainty across scales.

It needs two packages from outside CRAN: INLA from its own repository, and sabinaNSDM, whose `NSDM.InputData()`, `NSDM.FormattingData()` and `NSDM.SelectCovariates()` prepare the input. `MBM.Modelling()` accepts only that prepared object.

`coupling.intercept` and `coupling.covariates` both default to `"unpooled"`, which shares nothing between scales, so set them. No spatial field is fitted unless you give a mesh and PC priors. `cv.folds` splits at random, without spatial blocks. The default `inla.int.strategy = "eb"` is fast and understates uncertainty; use `"ccd"` for final runs. There are no tagged releases, so record the commit; the ordered-hierarchical intercept changed on 16 December 2026.

```r
install.packages("INLA", repos = c(getOption("repos"),
                 INLA = "https://inla.r-inla-download.org/R/stable"), dep = TRUE)
remotes::install_github("geoSABINA/sabinaNSDM")
remotes::install_github("JMoralBa/sabinaMBM")
library(sabinaMBM)
mesh <- create_mesh(nsdm_obj = selvars, edge = c(2, 10), offset = c(1, 5))   # selvars from sabinaNSDM
fit <- MBM.Modelling(jmbm_obj = selvars, spde.mesh = mesh,
  regional.pcprior.range = c(2, 0.01), regional.pcprior.sigma = c(1, 0.01),
  shared.pcprior.range = c(5, 0.01), shared.pcprior.sigma = c(1, 0.01),
  coupling.intercept = "ordered_hierarchical", coupling.covariates = "ordered_hierarchical")
plot(fit, which = "pred", layer = "mean")
```

Docs: https://github.com/JMoralBa/sabinaMBM
