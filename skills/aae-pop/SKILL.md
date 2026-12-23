---
name: aae-pop
description: aae.pop, an R package for simulating matrix population models. Use when projecting a Leslie or Lefkovitch matrix with covariates, density dependence, stochasticity, linked populations or interacting species.
license: CC0-1.0
metadata:
  package: cran:aae.pop
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("aae.pop")`. Each process is a mask, which picks matrix cells, plus a function applied to them. `dynamics()` joins them and `simulate()` runs replicates.

```r
library(aae.pop)
popmat <- rbind(c(0, 0, 2, 4, 7), c(0.25, 0, 0, 0, 0), c(0, 0.45, 0, 0, 0),
                c(0, 0, 0.70, 0, 0), c(0, 0, 0, 0.85, 0))
adults <- reproduction(popmat, dims = 3:5)
covs <- covariates(adults, function(x, nests, ...) x * nests)
dd <- density_dependence(adults, ricker(k = 40, exclude = 1:2))
noise <- demographic_stochasticity(all_classes(popmat), function(x) rpois(length(x), x))
popdyn <- dynamics(popmat, covs, dd, noise)
sims <- simulate(popdyn, nsim = 100, init = c(100, 50, 20, 10, 5),
  args = list(covariates = format_covariates(runif(20, 0.5, 1))))
pr_extinct(sims, threshold = 10); emps(sims)
```

The result is an array of replicate, class and time step, including the start. Matrix columns are the source class and rows the destination. The covariate series sets the run length and overrides `options = list(ntime =)`. Always give `init`; the default draws a random start.

`metapopulation()` and `multispecies()` combine `dynamics` objects. Fitting to data lives in the separate package `aae.pop.inference`.

Docs: https://aae-stats.github.io/aae.pop/
