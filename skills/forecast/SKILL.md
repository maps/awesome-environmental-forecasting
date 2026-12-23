---
name: forecast
description: forecast, the R package for ARIMA, ETS and related models. Use when a ts object has gaps, when you want fitted benchmark models to reuse, or when choosing between forecast and fable.
license: CC0-1.0
metadata:
  package: cran:forecast
  version: "9.1.0"
  checked: "2026-12-23"
  example: ran
---

Since 9.0.0 `ets()` accepts missing values, so fit the series as it is and leave the gaps unfilled. The same release adds functions that return a model you can keep, inspect and refit, then pass to `forecast()`: `rw_model()`, `mean_model()`, `theta_model()`, `spline_model()` and `croston_model()`. The one-step forms `naive()`, `meanf()`, `thetaf()`, `splinef()` and `croston()` still work. `croston_model()` and `spline_model()` do not accept missing values.

Version 9.1.0 corrects forecasts and prediction intervals for ETS(M,Ad,M), and prediction intervals for ETS(A,N,A) and ETS(M,N,A), so recompute stored results from those models. It also adds `type = "additive"` to `theta_model()` for additive seasonal adjustment. For tidy dataframes of many series, use the fable package by the same group.

```r
# install.packages("forecast")
library(forecast)

y <- AirPassengers
y[50:53] <- NA
fit <- ets(y)
fc <- forecast(fit, h = 12, level = c(80, 95))
snaive_fit <- rw_model(AirPassengers, lag = 12)   # seasonal naive
forecast(snaive_fit, h = 12)
```

Docs: https://pkg.robjhyndman.com/forecast/
