---
name: score4cast
description: score4cast, scoring for forecasts in the EFI long format. Use when scoring NEON, VERA or river chlorophyll challenge forecasts locally, or turning ensemble, parametric or quantile rows into CRPS.
license: CC0-1.0
metadata:
  package: github:eco4cast/score4cast
  version: "0.0.0.9000"
  checked: "2026-12-23"
  example: ran
---

`crps_logs_score(forecast, target)` joins the two tables and returns CRPS, log score and summary quantiles per forecast. It needs `site_id`, `datetime`, `family`, `variable`, `parameter` and `prediction`; add `model_id` and `reference_datetime` when the table holds several models or start dates, so they are scored apart.

Since December 2026, `family = "quantile"` takes one row per level, with the level in `parameter`; its log score is `NA`. Reinstall before scoring beta forecasts, because earlier builds never passed `shape2`. In the output, `quantile90` and `quantile10` are the 95% and 5% points. The challenge pages do not list the quantile family yet, so submit an ensemble or a listed distribution, checked with `neon4cast::forecast_output_validator()` from `eco4cast/neon4cast`. NEON targets are at `https://sdsc.osn.xsede.org/bio230014-bucket01/challenges/targets/project_id=neon4cast/duration=P1D/aquatics-targets.csv.gz`; the address in the neon4cast README no longer answers.

```r
# remotes::install_github("eco4cast/score4cast")
t0 <- as.POSIXct("2026-06-01", tz = "UTC"); t1 <- t0 + 86400
fc <- data.frame(model_id = "m", reference_datetime = t0, site_id = "BARC", datetime = t1,
                 family = "quantile", parameter = c("0.025", "0.25", "0.5", "0.75", "0.975"),
                 variable = "temperature", prediction = c(18, 20, 21, 22, 24))
obs <- data.frame(site_id = "BARC", datetime = t1, variable = "temperature", observation = 21.4)
score4cast::crps_logs_score(fc, obs)
```

Docs: https://github.com/eco4cast/score4cast
