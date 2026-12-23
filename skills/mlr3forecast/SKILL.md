---
name: mlr3forecast
description: mlr3forecast, forecasting tasks, learners and resampling for mlr3 in R. Use when benchmarking ARIMA or ETS against machine-learning forecasters, or turning a regr learner into a forecaster.
license: CC0-1.0
metadata:
  package: cran:mlr3forecast
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Classical learners have ids starting `fcst.`, such as `fcst.auto_arima` and `fcst.ets`. `recursive_forecaster(lrn("regr.ranger"), lags = 1:12)` turns any regression learner into a forecaster, and `direct_forecaster()` fits one model per step. `forecast(learner, task, 12L)` predicts beyond the data. Resample with `fcst.cv` or `fcst.holdout`, which keep time order; `cv` would mix past and future.

In 0.2.0 key columns of a multi-series task are no longer features by default, and `po("fcstavg")` became `po("fcst.avg")`. The website documents the development version, where `freq` and `period` behave differently, so check `?as_task_fcst` in the installed package. The package calls itself experimental.

```r
# install.packages(c("mlr3forecast", "mlr3learners"))
library(mlr3forecast)
library(mlr3learners)

df <- data.frame(date = seq(as.Date("2015-01-01"), by = "month", length.out = 96), flow = rnorm(96))
task <- as_task_fcst(df, target = "flow", order = "date", freq = "month")
learner <- recursive_forecaster(lrn("regr.lm"), lags = 1:12)
learner$train(task)
forecast(learner, task, 6L)
rr <- resample(task, lrn("fcst.ets"), rsmp("fcst.cv", horizon = 12L, folds = 3L))
rr$aggregate(msrs(c("regr.rmse", "fcst.mase")))
```

Docs: https://mlr3forecast.mlr-org.com
