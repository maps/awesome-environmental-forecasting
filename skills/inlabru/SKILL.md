---
name: inlabru
description: inlabru, an R interface to INLA for spatial latent Gaussian models. Use when fitting SPDE fields, point processes or distance-sampling data, or when older inlabru code fails on mesh functions or allow_combine.
license: CC0-1.0
metadata:
  package: cran:inlabru
  version: "2.15.0"
  checked: "2026-12-23"
  example: read
---

INLA comes from its own repository, so install both together: `install.packages(c("INLA", "inlabru"), repos = c(INLA = "https://inla.r-inla-download.org/R/testing", getOption("repos")))`. Load fmesher yourself; since 2.14.1 inlabru no longer attaches it, and `fm_mesh_2d()` or `fm_pixels()` are otherwise not found.

```r
library(INLA); library(inlabru); library(fmesher)
matern <- inla.spde2.pcmatern(gorillas_sf$mesh,
  prior.sigma = c(0.1, 0.01), prior.range = c(0.01, 0.01))
cmp <- ~ field(geometry, model = matern) + Intercept(1)
fit <- bru(cmp, bru_obs(geometry ~ ., family = "cp", data = gorillas_sf$nests,
  samplers = gorillas_sf$boundary, domain = list(geometry = gorillas_sf$mesh)),
  options = list(control.inla = list(int.strategy = "eb")))
lambda <- predict(fit, fm_pixels(gorillas_sf$mesh, mask = gorillas_sf$boundary),
                  ~ exp(field + Intercept))
```

Observation models are built with `bru_obs()`. Its `allow_combine` argument is deprecated since 2.14.0; use `is_rowwise`, which has the opposite sense, so `allow_combine = TRUE` becomes `is_rowwise = FALSE`. Set it to `FALSE` when the predictor sums over several input rows for one response.

The bundled gorillas and dolphin data have new meshes since 2.14.0, so results differ from older tutorials. Version 2.15.0 adds `tidy()`, `glance()` and `augment()` methods.

Docs: https://inlabru-org.github.io/inlabru/
