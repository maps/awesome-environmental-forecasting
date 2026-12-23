---
name: errortracer
description: ErrorTracer, R package that splits ecological forecast variance into parameter, driver and residual parts through brms. Use when budgeting forecast uncertainty or asking how far ahead a forecast stays informative.
license: CC0-1.0
metadata:
  package: cran:ErrorTracer
  version: "1.4.3"
  checked: "2026-12-23"
  example: ran
---

ErrorTracer fits a brms regression, predicts with noisy drivers and splits the predictive variance. It needs a Stan backend (rstan or cmdstanr). Initial-condition error is outside its budget.

`env_noise` takes absolute standard deviations when you give a named list, one value or one per forecast row, so let it grow with lead time. A single number means a fraction of each predictor's standard deviation.

```r
# install.packages(c("ErrorTracer", "rstan"))
library(ErrorTracer)
d <- data.frame(year = 1:60, temp = rnorm(60), rain = rnorm(60))
d$biomass <- 1 + 0.6 * d$temp - 0.3 * d$rain + rnorm(60, sd = 0.5)
train <- d[1:45, ]; future <- d[46:60, ]
priors <- extract_priors(lm(biomass ~ temp + rain, train))
fit  <- et_fit(biomass ~ temp + rain, data = train, priors = priors, chains = 2, cores = 2)
pred <- et_predict(fit, newdata = future,
                   env_noise = list(temp = seq(0.1, 1, length.out = 15), rain = 0.2))
decompose_uncertainty(pred)   # param_var, env_var, residual_var, total_var
shelf_life(pred, response_scale = range(train$biomass), time_col = "year")
```

`response_scale` is `c(min, max)`. Since 1.4.3 `et_predict()` uses every posterior draw by default; set `n_draws` to bound memory. A non-Gaussian family with `ar()` needs `cov = TRUE` in the term.

Docs: https://cran.r-project.org/package=ErrorTracer
