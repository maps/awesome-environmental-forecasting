---
name: hubevals
description: hubEvals, R scoring for hubverse forecast hubs. Use when evaluating model-output files from a forecasting hub, or computing WIS, coverage or relative skill per model.
license: CC0-1.0
metadata:
  package: cran:hubEvals
  version: "0.6.0"
  checked: "2026-12-23"
  example: ran
---

hubEvals scores hubverse model output (`model_id`, task columns, `output_type`, `output_type_id`, `value`) against an oracle output table that holds the task columns and `oracle_value`, and uses scoringutils underneath. Score once with `summarize = FALSE`, then summarise as often as you like with `summarize_model_out_scores()` (new in 0.6.0).

```r
# install.packages("hubEvals")
library(hubEvals)
fc <- expand.grid(model_id = c("a", "b"), location = c("x", "y"), horizon = 1:2,
                  output_type = "quantile", output_type_id = c(.05, .25, .5, .75, .95),
                  stringsAsFactors = FALSE)
fc$value <- 10 * fc$horizon + qnorm(fc$output_type_id, sd = ifelse(fc$model_id == "a", 1, 3))
truth <- expand.grid(location = c("x", "y"), horizon = 1:2, stringsAsFactors = FALSE)
truth$oracle_value <- 10 * truth$horizon + rnorm(4)
s <- score_model_out(hubUtils::as_model_out_tbl(fc), truth,
                     metrics = c("wis", "interval_coverage_90"), summarize = FALSE)
summarize_model_out_scores(s, by = "model_id", relative_metrics = "wis", baseline = "a")
```

Pass one `output_type` at a time. Every entry of `relative_metrics` must also be in `metrics`, and `"bias"` and interval coverage are refused there. For ordinal pmf targets give `output_type_id_order`. The result is a tibble since 0.3.0.

Docs: https://hubverse-org.github.io/hubEvals/
