---
name: bayesrecon
description: bayesRecon, R probabilistic reconciliation of hierarchical forecasts. Use when making count or Gaussian forecasts add up across sites, regions or time, or when code written for bayesRecon 0.3 fails.
license: CC0-1.0
metadata:
  package: cran:bayesRecon
  version: "1.0.2"
  checked: "2026-12-23"
  example: ran
---

1.0.0 renamed arguments and results, so 0.3 code fails. Inputs are now `base_fc`, `base_fc_mean`, `base_fc_cov` and `residuals`; results are `bottom_rec_mean`, `bottom_rec_cov`, `bottom_rec_samples` and `upper_rec_samples`. `reconc_gaussian()` can estimate the covariance from `residuals`, and the new `reconc_t()` also accounts for its uncertainty.

`A` is the aggregation matrix (upper rows, bottom columns), and base forecasts are ordered upper series first, then bottom.

```r
# install.packages("bayesRecon")
library(bayesRecon)
A <- matrix(c(1, 1), nrow = 1)
bottom <- matrix(rnorm(200, 10), 100)
y <- cbind(rowSums(bottom), bottom)
res <- scale(y, scale = FALSE)                     # T x n in-sample residuals
g <- reconc_gaussian(A, base_fc_mean = c(21, 10, 10), residuals = res, return_upper = TRUE)
t <- reconc_t(A, base_fc_mean = c(21, 10, 10), y_train = ts(y), residuals = res)
counts <- list(rpois(1e4, 20), rpois(1e4, 9), rpois(1e4, 10))
b <- reconc_BUIS(A, counts, in_type = "samples", distr = "discrete", seed = 1)
rowMeans(b$bottom_rec_samples)
```

`reconc_gaussian()` and `reconc_t()` return only the bottom series unless `return_upper = TRUE`. Use `reconc_BUIS()` for counts, and `reconc_TDcond()` for large hierarchies with Gaussian upper and discrete bottom series.

Docs: https://idsia.github.io/bayesRecon/
