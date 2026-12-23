---
name: forecoml
description: FoRecoML, R forecast reconciliation with random forest, xgboost, lightgbm or mlr3. Use when linear reconciliation such as MinT is not enough for a hierarchy across series, time scales or both.
license: CC0-1.0
metadata:
  package: cran:FoRecoML
  version: "1.1.1"
  checked: "2026-12-23"
  example: ran
---

FoRecoML learns a nonlinear map from the base forecasts of all series to the bottom series, then sums up, so the result is coherent. `csrml()` works across series, `terml()` across time scales and `ctrml()` across both. It gives point forecasts.

Training needs past base forecasts (`hat`) paired with what happened (`obs`, bottom series only), so produce them by rolling-origin forecasting first. Columns run upper series first, then bottom.

```r
# install.packages("FoRecoML")
library(FoRecoML)
A <- t(c(1, 1)); dimnames(A) <- list("A", c("B", "C"))
m <- c(20, 10, 10); nm <- list(NULL, c("A", "B", "C"))
hat  <- matrix(rnorm(300, m), 100, byrow = TRUE, dimnames = nm)
obs  <- matrix(rnorm(200, 10), 100, dimnames = list(NULL, c("B", "C")))
base <- matrix(rnorm(6, m), 2, byrow = TRUE, dimnames = nm)
r <- csrml(base = base, hat = hat, obs = obs, agg_mat = A, approach = "randomForest")
fitted <- extract_reconciled_ml(r)
csrml(base = base, agg_mat = A, fit = fitted)     # reuse without retraining
```

Other approaches are `"xgboost"`, `"lightgbm"` and `"mlr3"` with `params = list(.key = "regr.ranger")`. Set `sntz = TRUE` to turn negative forecasts into zero. `terml()` and `ctrml()` take `agg_order`. Results are FoReco `foreco` objects since 1.1.0.

Docs: https://danigiro.github.io/FoRecoML/
