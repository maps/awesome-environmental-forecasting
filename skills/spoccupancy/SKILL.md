---
name: spoccupancy
description: spOccupancy, an R package for Bayesian occupancy models with spatial effects. Use when fitting single or multi-species spatial occupancy, or when rechecking predictions or AR(1) results from earlier versions.
license: CC0-1.0
metadata:
  package: cran:spOccupancy
  version: "0.8.2"
  checked: "2026-12-23"
  example: ran
---

Redo predictions made before 0.8.2 if the model had non-spatial random effects or was fitted with `NNGP = FALSE`; some came out wrong or scrambled.

One fault remains in 0.8.2 and is fixed only on GitHub (0.8.2.9000). With `ar1 = TRUE`, the samplers in `stPGOcc()`, `svcTPGOcc()`, `svcTPGBinom()`, `stIntPGOcc()` and `svcTIntPGOcc()` target the wrong posterior for the temporal correlation. Install from GitHub for those models. `tPGOcc()` is correct. The GitHub version also adds false-positive models such as `fpPGOcc()`, which CRAN lacks.

Spatial functions take `n.batch` and `batch.length`; `PGOcc()` takes `n.samples`. Coordinates must be projected. In `predict()`, `X.0` needs an intercept column and the covariates scaled as in the fit.

```r
install.packages("spOccupancy")
library(spOccupancy)
s <- simOcc(J.x = 8, J.y = 8, n.rep = rep(4, 64), beta = c(0.5, -0.5), alpha = c(0.7, 0.4),
            sp = TRUE, cov.model = "exponential", sigma.sq = 1, phi = 5)
dat <- list(y = s$y, occ.covs = data.frame(elev = s$X[, 2]),
            det.covs = list(wind = s$X.p[, , 2]), coords = s$coords)
fit <- spPGOcc(~ elev, ~ wind, data = dat, priors = list(phi.unif = c(3 / 1, 3 / 0.1)),
               n.batch = 40, batch.length = 25, n.burn = 500, n.neighbors = 5, n.chains = 2)
pred <- predict(fit, X.0 = cbind(1, c(-1, 0, 1)), coords.0 = matrix(runif(6), 3))
colMeans(pred$psi.0.samples)
```

Docs: https://www.doserlab.com/files/spoccupancy-web/
