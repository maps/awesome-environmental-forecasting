---
name: bayesiandeb
description: BayesianDEB, an R package that fits dynamic energy budget models in Stan. Use when estimating growth, reproduction or toxicity (DEBtox) parameters with uncertainty from lab data on animals such as earthworms or Daphnia.
license: CC0-1.0
metadata:
  package: cran:BayesianDEB
  version: "0.2.1"
  checked: "2026-12-23"
  example: ran
---

Fitting needs cmdstanr, which is not on CRAN, and a one-time CmdStan build of about ten minutes. Data checks, priors and simulators work without them.

```r
# install.packages("BayesianDEB")
# install.packages("cmdstanr", repos = c("https://stan-dev.r-universe.dev", getOption("repos")))
# cmdstanr::install_cmdstan()
library(BayesianDEB)
data(eisenia_growth)
dat <- bdeb_data(growth = eisenia_growth[eisenia_growth$id == 1, ])   # id, time (days), length (cm)
mod <- bdeb_model(dat, type = "individual", priors = prior_species("Eisenia_fetida"))
fit <- bdeb_fit(mod, chains = 4, iter_sampling = 1000)
bdeb_diagnose(fit)
summary(fit)
bdeb_derived(fit, quantities = c("L_inf", "growth_rate"))
```

`length` is structural length, so multiply measured lengths by the shape coefficient first. `"individual"` and `"growth_repro"` take exactly one animal; use `"hierarchical"` for several. `"debtox"` fits one curve per concentration and averages animals within it. Temperature and food are constant through an experiment, and there is no survival endpoint.

Use `summary(fit)`; `bdeb_summary()` is deprecated since 0.2.0. Give temperature as `list(T_obs =, T_ref =, T_A =)` in kelvin.

Docs: https://github.com/sciom/BayesianDEB
