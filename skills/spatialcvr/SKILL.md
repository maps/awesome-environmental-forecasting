---
name: spatialcvr
description: spatialcvR, an R package for spatial block and cluster cross-validation folds. Use when splitting point data for any R model or checking how close test points sit to training points.
license: CC0-1.0
metadata:
  package: cran:spatialcvR
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spatialcvR")`. `spatial_folds()` returns row indices and fits nothing, so loop over `folds$folds` with your own model.

```r
library(spatialcvR)
data(sample_spatial_data); d <- sample_spatial_data
folds <- spatial_folds(d, x = "longitude", y = "latitude", k = 5, method = "block", seed = 1)
pred <- numeric(nrow(d))
for (f in folds$folds) {
  m <- lm(target ~ variable1 + variable2, data = d[f$train, ])
  pred[f$test] <- predict(m, d[f$test, ])
}
spatial_metrics(d$target, pred)
detect_spatial_leakage(d, folds, x = "longitude", y = "latitude")
```

Use `method = "block"` or `"cluster"`. In 0.1.0 `method = "buffer"` checks `buffer_radius` and then returns plain random folds with no points excluded; the source marks it as a placeholder. For buffered folds use `make_folds(xy, "bloo", radius =)` from spatialmllab.

Set `block_size = c(width, height)` in coordinate units, longer than the range of autocorrelation; the default is a grid of about `sqrt(k)` blocks per side. The leakage threshold defaults to a tenth of the mean train-test distance. Pass your own `threshold`, because the buffer folds also score as low risk.

Docs: https://sowsalim01.github.io/spatialcvR/
