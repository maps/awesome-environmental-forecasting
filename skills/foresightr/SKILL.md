---
name: foresightr
description: foresightr, R forecasting that picks its model by rolling backtest. Use when you want intervals from errors observed in the past, or an interval for the total of the next k periods.
license: CC0-1.0
metadata:
  package: cran:foresightr
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

`backtest()` replays 36 past origins, scores 11 candidate models and an average of the best, and forecasts with the winner. The intervals are empirical quantiles of the relative backtest errors at each horizon. `total_forecast(bt, 6)` gives an interval for a sum, measured on past sums; adding monthly limits would overstate it.

The default metric is MAPE, which cannot score periods whose actual value is zero, so set `metric = "mase"` or `"mae"` for counts, rainfall or intermittent flow. Zeros also drop the log and Holt-Winters models, with a warning. A `ts` carries its period; a plain vector needs `period =`. The defaults train on at least 48 observations, so a series shorter than 84 gets fewer than 36 origins without a warning, and one shorter than 60 raises an error. Load it before or after tsibble and fabletools with care, because it masks `fill_gaps()`, `box_cox()` and `inv_box_cox()`. Installing from source compiles Rust; CRAN binaries avoid that.

```r
# install.packages("foresightr")
library(foresightr)

bt <- backtest(AirPassengers, horizon = 12, metric = "mase")
bt                      # ranking and choice
bt$forecast             # mean, lower_80, upper_80, lower_95, upper_95
total_forecast(bt, 6)
fit <- fit_model(model_theta(), AirPassengers)
predict(fit, h = 12)
```

Docs: https://strategicprojects.github.io/foresightr/
