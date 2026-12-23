---
name: fasster
description: fasster, a fable model whose seasonal pattern switches between groups. Use when sub-daily series behave differently on weekdays, weekends, holidays or seasons, in R.
license: CC0-1.0
metadata:
  package: cran:fasster
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

`FASSTER()` is a model function for fable's `model()`. The `%S%` operator fits separate components for each level of a variable: `we %S% (fourier(24, 3) + trend(1))` gives weekends their own daily cycle and trend. The components are `trend()`, `season()`, `fourier()`, `ARMA()` and plain regressors.

It has been on CRAN since January 2026, so `install.packages` works. It loads `fabletools` itself; add `fable` for other models to compare. The future values of the switching variable and of any regressor must be in the tsibble you pass as `new_data`. Parameters come from a filtering and smoothing heuristic, so check it against `ETS()` or `ARIMA()` by cross-validation.

```r
# install.packages(c("fasster", "fable"))
library(fasster)
library(fable)
library(tsibble)

n <- 14 * 24
load <- tsibble(time = as.POSIXct("2025-01-06", tz = "UTC") + 3600 * (0:(n - 1)), index = time)
load$we <- as.POSIXlt(load$time)$wday %in% c(0, 6)
load$y <- 10 + 3 * sin(2 * pi * (0:(n - 1)) / 24) * (1 + load$we) + rnorm(n, 0, 0.2)
fit <- model(load, f = FASSTER(y ~ we %S% (fourier(24, 3) + trend(1))))
future <- new_data(load, 24)
future$we <- FALSE
forecast(fit, new_data = future)
```

Docs: https://fasster.tidyverts.org
