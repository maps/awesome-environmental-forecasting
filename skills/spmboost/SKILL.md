---
name: spmboost
description: spmboost, an R package for boosting with a Gaussian-process spatial effect. Use when selecting nonlinear covariate effects by mboost on point data with spatially correlated residuals.
license: CC0-1.0
metadata:
  package: cran:spmboost
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spmboost")`. It extends mboost and uses its base-learners (`bbs()`, `bols()`, `btree()`), refitting the spatial covariance with spmodel at every iteration. Only a Gaussian response is supported.

```r
library(mboost); library(spmboost)
set.seed(1); n <- 100
d <- data.frame(sx = runif(n), sy = runif(n), x1 = runif(n))
d$y <- sin(2 * pi * d$x1) + d$sx + rnorm(n, sd = 0.3)
mod <- spmboost(y ~ bbs(x1), data = d, spcov_type = "exponential", xcoord = "sx", ycoord = "sy",
                control = boost_control(mstop = 20))
cv <- spat_cvrisk(mod, spat_cv(d, k = 5, coords = c("sx", "sy")))
mod[mstop(cv)]
predict(mod, newdata = d[1:5, ])
```

Choose the number of iterations with `spat_cvrisk()`. The mboost function `cvrisk()` runs on these models without an error, yet the help page says it cannot be used. Subsetting with `mod[i]` changes the model in place.

`predict()` adds the kriged spatial effect by default; `spatial = "only"` returns that part. `spat_cvrisk()` leaves it out unless `include_spatial = TRUE`, which suits test points inside the sampled area. Distances are Euclidean, so use projected coordinates.

Docs: https://cran.r-project.org/web/packages/spmboost/spmboost.pdf
