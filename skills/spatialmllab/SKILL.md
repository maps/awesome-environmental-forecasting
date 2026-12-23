---
name: spatialmllab
description: spatialmllab, base R tools for validating prediction maps. Use when making block, buffered or kNNDM folds, mapping the area of applicability, or fitting GWR and multiscale GWR without heavy dependencies.
license: CC0-1.0
metadata:
  package: cran:spatialmllab
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("spatialmllab")`. The core needs only packages that ship with R.

```r
library(spatialmllab)
s <- reference_samples(); xy <- s[, c("x", "y")]; X <- s[, paste0("c", 1:5)]
folds <- make_folds(xy, "knndm", k = 5, pred_xy = reference_prediction_xy())
cv <- cross_validate("ols", X, s$target, xy, folds, cat = c(c4 = 4))
unlist(cv$metrics)
a <- aoa_train(X, folds = folds, cat = c(c4 = 4))
head(predict(a, X))   # columns DI and AOA
```

Coordinates must be projected and in metres. Schemes are `"random"`, `"blocks"` and `"hex"` (both need `size`), `"cluster"`, `"bloo"` (needs `radius`) and `"knndm"` (needs `pred_xy`). When samples are not clustered relative to the prediction points, `"knndm"` returns random folds.

`cross_validate()` accepts `"ols"`, `"gwr"` or your own function of `(X, y, xy)` that returns a predictor of `(X, xy)`, which is how to score a random forest. Declare categorical covariates in `cat` as a named count of levels, with codes starting at 0. `mgwr_fit()` returns coefficients on the standardised scale, and its inference step needs memory of order k times n squared.

Docs: https://geophilo1.gitlab.io/spatialmllab/
