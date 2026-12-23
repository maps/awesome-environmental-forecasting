---
name: bayesrtmb
description: BayesRTMB, Stan-like Bayesian models written in R on top of RTMB. Use when you want NUTS, MAP or variational fits without a C++ compile step, or a quick mixed model, t test or factor analysis with posteriors.
license: CC0-1.0
metadata:
  package: cran:BayesRTMB
  version: "0.5.1"
  checked: "2026-12-23"
  example: ran
---

Model code uses Stan's block structure and distribution names (`normal`, `exponential`, `binomial`), written in R inside `rtmb_code()`. Declare parameters with `Dim()`, which carries bounds, and `random = TRUE` for Laplace-integrated effects.

One model object gives every estimate: `$sample()` for NUTS, `$optimize()` for MAP, `$variational()`, and `$classic()` for frequentist output from the wrappers. Iterations are `sampling` and `warmup`, not one total. Chains run in sequence unless you set `parallel = TRUE`, which needs the `future` package. Wrappers such as `rtmb_glmer()` default to flat priors. Release 0.5.1 corrected bridge sampling and several Jacobians, so recompute marginal likelihoods and Bayes factors from earlier versions.

```r
library(BayesRTMB)
code <- rtmb_code(
  parameters = { a <- Dim(1); b <- Dim(1); sigma <- Dim(lower = 0) },
  model = {
    Y ~ normal(a + b * x, sigma)
    a ~ normal(0, 10)
    b ~ normal(0, 10)
    sigma ~ exponential(1)
  }
)
mdl <- rtmb_model(list(Y = debate$sat, x = debate$talk), code)
mdl$sample(sampling = 500, warmup = 500, chains = 2)$summary()
```

Install with `install.packages("BayesRTMB")`.

Docs: https://norimune.github.io/BayesRTMB/
