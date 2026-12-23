---
name: scoringutils
description: scoringutils, R package to score and compare probabilistic forecasts. Use when scoring quantile, sample or binary forecasts in R, when models have missing forecasts, or when older scoringutils code errors.
license: CC0-1.0
metadata:
  package: cran:scoringutils
  version: "2.3.0"
  checked: "2026-12-23"
  example: ran
---

Validate the data with an `as_forecast_<type>()` constructor, then call `score()` and `summarise_scores()`. When models did not all forecast the same targets, use `filter_scores()` or `impute_missing_scores()` (new in 2.3.0) between scoring and summarising, so models are compared on the same targets.

```r
# install.packages("scoringutils")
library(scoringutils)
fc <- as_forecast_quantile(example_quantile,
  forecast_unit = c("model", "location", "target_end_date", "target_type", "horizon"))
s <- score(fc)
common <- filter_scores(s, strategy = filter_to_intersection())
filled <- impute_missing_scores(s, strategy = impute_worst_score())
summarise_scores(common, by = c("model", "target_type"))
```

2.3.0 turns several silent mistakes into errors: a metric column in `by`, renaming a column onto one that exists, and one forecast unit with two observed values. The last usually means a column is missing from `forecast_unit`. For binary forecasts, `predicted` is the probability of the second factor level of `observed`. `add_relative_skill()` runs no significance test unless you set `test_type`.

Docs: https://epiforecasts.io/scoringutils/
