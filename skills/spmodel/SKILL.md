---
name: spmodel
description: spmodel, an R package for spatial linear and generalised linear models. Use when fitting or kriging point or areal data with splm() or spglm(), or comparing results across spmodel versions.
license: CC0-1.0
metadata:
  package: cran:spmodel
  version: "0.15.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spmodel")`. Use `splm()` and `spglm()` for points, `spautor()` and `spgautor()` for areas.

```r
library(spmodel)
fit <- splm(sulfate ~ 1, data = sulfate, spcov_type = "spherical")
summary(fit)
kcv(fit, k = 5)
predict(fit, newdata = sulfate_preds, interval = "prediction")
sims <- conditional(fit, newdata = sulfate_preds, samples = 200)   # sites x samples
glm <- spglm(presence ~ elev, family = "binomial", data = moose, spcov_type = "exponential")
glance(glm)
```

Version 0.15.0 changed the Laplace log-likelihood of `spglm()` and `spgautor()`: it restores a constant term and, for `estmethod = "ml"`, uses a different determinant. AIC, BIC and log-likelihood from earlier versions are on another scale, so refit every candidate in one version before comparing.

Since 0.14.0, `splm()` and `spautor()` report t-tests with Satterthwaite degrees of freedom when n is 500 or less. Set `ddf = "asymptotic"` for the earlier z-tests. That release also added `kcv()`, `conditional()` simulation for point models (areal models follow in 0.15.0) and `decorrelate()`, which removes spatial correlation from the data and fits a random forest or xgboost model to the result.

Docs: https://usepa.github.io/spmodel/
