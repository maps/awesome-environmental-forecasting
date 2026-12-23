---
name: fable-bayesrecon
description: fable.bayesRecon, Bayesian forecast reconciliation for fable in R. Use when reconciling a tsibble hierarchy inside a fable workflow, above all count series or short training data.
license: CC0-1.0
metadata:
  package: cran:fable.bayesRecon
  version: "0.2.2"
  checked: "2026-12-23"
  example: ran
---

These functions go inside `reconcile()`, where `min_trace()` would go, and `forecast()` does the work. `bayesRecon_t()` gives Student-t forecasts that account for an uncertain covariance, which helps with short series; it stops unless every base forecast is Normal. `bayesRecon_BUIS()` takes other base distributions and is the choice for counts, but continuous bottom series need continuous upper ones. `bayesRecon_MixCond()` and `bayesRecon_TDcond()` handle Gaussian upper series with discrete bottom series; use TDcond for large hierarchies.

```r
# install.packages(c("fable.bayesRecon", "fable"))
library(fable); library(fabletools); library(tsibble); library(dplyr); library(fable.bayesRecon)
d <- as_tsibble(data.frame(month = rep(yearmonth("2020 Jan") + 0:47, 2),
                           site = rep(c("A", "B"), each = 48), n = rpois(96, 20)),
                index = month, key = site)
fit <- d |> aggregate_key(site, n = sum(n)) |>
  model(base = ETS(n)) |>
  reconcile(trec = bayesRecon_t(base), buis = bayesRecon_BUIS(base))
forecast(fit, h = "3 months")
```

Sample-based methods keep 1000 samples by default; raise `n_samples` for tail quantiles. For count base models the docs pair it with the fable.intermittent package.

Docs: https://cran.r-project.org/web/packages/fable.bayesRecon/vignettes/fable.bayesRecon.html
