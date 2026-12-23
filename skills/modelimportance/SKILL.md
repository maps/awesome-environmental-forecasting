---
name: modelimportance
description: modelimportance, R measure of how much each model adds to an ensemble forecast. Use when deciding which models to keep or weight in a hubverse ensemble.
license: CC0-1.0
metadata:
  package: cran:modelimportance
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

A model can score poorly alone and still improve the ensemble. `model_importance()` measures that by rebuilding the ensemble without it: `"lomo"` leaves one model out, and `"lasomo"` averages over all subsets (Shapley weights with `subset_wt = "perm_based"`), whose cost grows exponentially with the number of models. Positive values mean the model helps.

```r
# install.packages("modelimportance")
library(modelimportance)
fc <- expand.grid(model_id = c("a", "b", "c"), reference_date = as.Date("2026-01-01") + 7 * 0:3,
                  location = "x", horizon = 1L, output_type = "quantile",
                  output_type_id = c(.1, .5, .9), stringsAsFactors = FALSE)
fc$target_end_date <- fc$reference_date + 7
fc$value <- 10 + qnorm(fc$output_type_id, sd = c(a = 1, b = 2, c = 4)[fc$model_id])
truth <- unique(fc[c("location", "target_end_date", "output_type")])
truth$oracle_value <- 10 + rnorm(4)
imp <- model_importance(fc, truth, ensemble_fun = "simple_ensemble", importance_algorithm = "lomo")
aggregate(imp, by = "model_id")
```

Input is hubverse model output with one `output_type` (mean, median, quantile or pmf). The forecast date column must be `forecast_date`, `origin_date` or `reference_date`. `aggregate()` rounds to two decimals and skips tasks a model missed, unless you set `na_action` to `"worst"` or `"average"`. Call `future::plan(multisession)` to run in parallel.

Docs: https://mkim425.github.io/modelimportance/articles/get-started.html
