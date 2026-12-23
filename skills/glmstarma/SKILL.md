---
name: glmstarma
description: glmSTARMA, an R package for space-time autoregressive models of counts and other non-Gaussian series. Use when forecasting case counts, sightings or rates over a fixed set of areas with spatial weight matrices.
license: CC0-1.0
metadata:
  package: cran:glmSTARMA
  version: "1.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("glmSTARMA")`. The series is a matrix with locations in rows and times in columns. `wlist` is a list of weight matrices whose first element is the identity.

```r
library(glmSTARMA)
set.seed(42); W <- generateW("rectangle", dim = 25, maxOrder = 2, width = 5)
sim <- glmstarma.sim(100, parameters = list(intercept = 0.6, past_obs = matrix(c(0.3, 0.2), 2)),
  model = list(intercept = "homogeneous", past_obs = 1), wlist = W, family = vpoisson("log"))
fit <- glmstarma(sim$observations, model = list(past_obs = 1), wlist = W, family = vpoisson("log"))
summary(fit)
predict(fit, n.ahead = 4)
```

Families are the package's own: `vpoisson()`, `vnegative.binomial()`, `vgamma()` and so on. In `past_obs`, each entry is the maximum spatial order for one time lag, so `c(2, 1)` means order 2 at lag 1 and order 1 at lag 2.

Version 1.2.0 renamed the arguments of `dglmstarma()`, which also models the dispersion: use `model_mean`, `model_dispersion`, `family`, `covariates_mean` and `covariates_dispersion`. Wrap covariates that are constant over time in `TimeConstant()`, and those constant over space in `SpatialConstant()`. Supply future values of time-varying covariates through `newxreg`.

Docs: https://github.com/stmaletz/glmSTARMA
