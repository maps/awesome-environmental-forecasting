---
name: inlaops
description: inlaops, versioning and serving of inlabru models in R. Use when you put an inlabru or INLA fit behind a REST endpoint with credible intervals, pin model versions, or score one on held-out data.
license: CC0-1.0
metadata:
  package: cran:inlaops
  version: "0.1.2"
  checked: "2026-12-23"
  example: read
---

Connects `bru` fits to vetiver, pins and plumber, so clients without R can post covariates or coordinates and get back `.pred`, `.pred_low`, `.pred_high` and `.pred_sd`. Models fitted to points are served; areal fits are not yet.

Installing inlaops brings neither INLA, which is not on CRAN, nor the serving packages. Fit with `control.compute = list(config = TRUE)`, or the endpoint cannot sample the posterior. Give `pred_formula` as a character string, because the metadata is stored as YAML. Requests use 200 posterior samples unless you set `n_samples` in the metadata. For a parsnip fit from `bru_reg()`, pass the inner `fit$fit` to `vetiver_model()`. `.pred_low` and `.pred_high` are a 95% credible interval for whatever `pred_formula` computes; a linear predictor leaves out observation noise, so new observations scatter wider. The same goes for `bru_score()` (CRPS, log, squared-error and Dawid-Sebastiani scores): put the random draw in its formula, for example `~ rpois(length(x1), exp(Intercept + x1))`.

```r
install.packages(c("inlaops", "vetiver", "pins", "plumber"))
install.packages("INLA", repos = c(getOption("repos"),
                 INLA = "https://inla.r-inla-download.org/R/stable"), dep = TRUE)
library(inlabru); library(vetiver); library(pins); library(plumber); library(inlaops)
fit <- bru(y ~ Intercept(1) + x1 + x2, family = "gaussian", data = dat,
           options = bru_options(control.compute = list(config = TRUE)))
v <- vetiver_model(fit, "my_model",
                   metadata = list(pred_formula = "~ Intercept + x1 + x2"))
board <- board_folder("model-store", versioned = TRUE)
vetiver_pin_write(board, v)
pr() |> vetiver_api(v) |> pr_run(port = 8088)     # POST rows to /predict
```

Docs: https://novica.github.io/inlaops/
