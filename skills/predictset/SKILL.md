---
name: predictset
description: predictset, conformal intervals and prediction sets for any R model. Use when adding calibrated intervals or class sets to a regression or classifier in R, or re-running predictset results from before 0.4.0.
license: CC0-1.0
metadata:
  package: cran:predictset
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

predictset covers split, CV+, jackknife+, quantile, weighted, Mondrian and adaptive conformal methods for regression, and APS, RAPS and LAC sets for classification. The guarantee assumes exchangeable data; for spatial data see spconform and for time series conformalForecast.

Use 0.4.0 or newer and re-run older results. Before it, a formula or fitted `model` was ignored and `lm(y ~ .)` fitted in its place, `conformal_aci()` updated in the wrong direction, APS and RAPS sets came out too large, and `conformal_weighted()` gave every test point the same quantile.

```r
# install.packages("predictset")
library(predictset)
x <- matrix(rnorm(1500), ncol = 3, dimnames = list(NULL, c("a", "b", "c")))
y <- 2 * x[, 1] + rnorm(500)
x_new <- matrix(rnorm(150), ncol = 3, dimnames = list(NULL, c("a", "b", "c")))
r <- conformal_split(x, y, model = y ~ a, x_new = x_new, alpha = 0.1, seed = 1)
cv <- conformal_cv(x, y, model = y ~ a, x_new = x_new, alpha = 0.1)
head(cbind(r$pred, r$lower, r$upper))
```

`x` is a matrix with column names that match the formula. Wrap other learners with `make_model(train_fun, predict_fun, type)`. `conformal_aps()` and `conformal_raps()` now randomise by default, so pass `seed`. Give `conformal_weighted()` the test weights in `weights_new`. Bounds can be infinite for very small samples.

Docs: https://charlescoverdale.github.io/predictset/
