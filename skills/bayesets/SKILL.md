---
name: bayesets
description: BayesETS, Bayesian exponential smoothing in R. Use when a short monthly, quarterly or yearly series needs intervals that include doubt about parameters and about which ETS model is right.
license: CC0-1.0
metadata:
  package: cran:BayesETS
  version: "0.1.1"
  checked: "2026-12-23"
  example: ran
---

`bets()` fits the additive ETS models, integrates over their smoothing parameters and averages them by posterior probability, where `forecast::ets()` picks one model and plugs in point estimates. It is fast enough for many series: the authors report about 0.1 s per monthly series.

Only additive errors, trends and seasonality are supported, so model a multiplicative series on the log scale and transform back yourself. The fit uses random draws, so set a seed. `predict()` gives 80% and 95% intervals by default; `return_paths = TRUE` adds `n_traj` sample paths, which you need for totals over the horizon. The printed fit shows each model's weight and the posterior probability of trend and seasonality.

```r
# install.packages("BayesETS")
library(BayesETS)

set.seed(1)
fit <- bets(USAccDeaths)
print(fit)
fc <- predict(fit, h = 12, level = c(80, 95))
print(fc)
```

Docs: https://github.com/LorenzoZambon/BayesETS
