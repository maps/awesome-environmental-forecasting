---
name: brms
description: brms, Bayesian multilevel regression with Stan from R formulas. Use when you fit a brm model, especially on a machine with no C++ toolchain, or need PIT values, densities or quantiles from predictions.
license: CC0-1.0
metadata:
  package: cran:brms
  version: "2.24.1"
  checked: "2026-12-23"
  example: ran
---

Since 2.24.0 `backend = "stanli"` fits a model with no compile step, which suits sessions without a C++ toolchain and short models that you change often. The stanli package is not on CRAN: install its binary from `https://seantalts.r-universe.dev`. A source install does need a compiler and takes long. This backend refuses OpenCL and `future`, and its Pathfinder runs a single path. Set it for a session with `options(brms.backend = "stanli")`; the other choices are `"rstan"` and `"cmdstanr"`.

`posterior_predict` gained `output`, which returns `"probability"`, `"pit"`, `"density"` or `"quantile"` (with `p`) in place of random draws. Version 2.24 also adds the `ordbeta` family for data in the closed unit interval.

```r
install.packages("stanli", repos = c("https://seantalts.r-universe.dev",
                                     "https://cloud.r-project.org"))
library(brms)
fit <- brm(count ~ zAge + zBase * Trt + (1 | patient), data = epilepsy,
           family = poisson(), backend = "stanli", chains = 4, cores = 4)
summary(fit)
pit <- posterior_predict(fit, output = "pit")
q90 <- posterior_predict(fit, output = "quantile", p = 0.9)
```

Install with `install.packages("brms")`.

Docs: https://paulbuerkner.com/brms/
