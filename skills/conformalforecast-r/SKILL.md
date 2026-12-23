---
name: conformalforecast-r
description: conformalForecast, R conformal intervals for multi-step time-series forecasts. Use when calibrating forecast intervals from the forecast package, updating them as data arrive, or fixing code that reads model$alpha.
license: CC0-1.0
metadata:
  package: cran:conformalForecast
  version: "0.2.1"
  checked: "2026-12-23"
  example: ran
---

Build a record of rolling-origin errors with `cvforecast()`, then calibrate with `conformal(method = "scp")`, `"acp"`, `"pid"` or `"acmcp"`. `update()` extends a calibrated object when observations arrive, and works for all four methods since 0.2.0.

0.2.0 also fixed the lower-tail scores in `scp()` and `acp()`, so recompute older intervals made with `symmetric = FALSE` (the default). Stored settings moved to `object$model$args`.

```r
# install.packages("conformalForecast")
library(conformalForecast)               # attaches forecast
y <- arima.sim(n = 400, list(ar = c(0.8, -0.5)))
far2 <- function(x, h, level) forecast(Arima(x, order = c(2, 0, 0)), h = h, level = level)
fc <- cvforecast(head(y, 395), forecastfun = far2, h = 3, level = 95,
                 forward = TRUE, initial = 1, window = 100)
cp <- conformal(fc, method = "acmcp", ncal = 100, rolling = TRUE)
cp <- update(cp, new_data = as.numeric(tail(y, 5)), forecastfun = far2)
coverage(cp, level = 95)
accuracy(cp, byhorizon = TRUE)
```

Set `ncal`: the default is only 10. `pid()` stops on its defaults unless you give `scorecastfun` or `scorecast = FALSE`. For a model with point forecasts only, use `level = NULL` in `cvforecast()` and pass `alpha` when calibrating.

Docs: https://xqnwang.github.io/conformalForecast/
