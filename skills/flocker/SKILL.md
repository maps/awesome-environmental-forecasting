---
name: flocker
description: flocker, an R package for occupancy models in Stan with brms formulas. Use when fitting occupancy with smooths or random effects, two-level occupancy, or augmented multi-species models written for flocker 1.0.
license: CC0-1.0
metadata:
  package: cran:flocker
  version: "1.1-0"
  checked: "2026-12-23"
  example: ran
---

Reach for flocker when occupancy or detection needs brms features such as splines, random effects or custom priors. It needs a working Stan toolchain, through rstan or cmdstanr.

Two changes in 1.1-0 break augmented models. Every species in `obs` must have at least one detection, and you add never-observed species with `n_aug` in `make_flocker_data(type = "augmented")`. Fit those with `augmented = TRUE` and group species effects by `ff_species`. `get_Z()` now returns a list for them: `unit` for species at sites and `level2` for the species themselves. Single-level and multiseason models still return an array. Recompute `get_Z()` from earlier versions for multiseason and augmented models, because 1.1-0 corrects those probabilities.

New type `"twolevel_single"` handles groups of units that may be absent altogether: give `level2_group` in the data call and `f_meta` in `flock()`.

If compilation is killed for lack of memory, lower the C++ optimisation level in `~/.R/Makevars`.

```r
install.packages("flocker")
library(flocker)
sfd <- simulate_flocker_data(n_pt = 30, n_sp = 5)
fd  <- make_flocker_data(sfd$obs, sfd$unit_covs, sfd$event_covs)
fit <- flock(f_occ = ~ uc1 + (1 | species), f_det = ~ uc1 + ec1, flocker_data = fd,
             chains = 1, iter = 300)
z <- get_Z(fit)                       # units x posterior draws
```

Docs: https://jsocolar.github.io/flocker/
