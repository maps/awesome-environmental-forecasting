---
name: sdmtmb
description: sdmTMB, an R package for spatial and spatiotemporal species models. Use when fitting survey catch or presence data, computing abundance indices, or updating sdmTMB code written before 1.2.0.
license: CC0-1.0
metadata:
  package: cran:sdmTMB
  version: "1.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("sdmTMB")`. Since 1.2.0 the index functions take the fit and the grid directly; the `return_tmb_object` step through `predict()` is deprecated.

```r
library(sdmTMB)
mesh <- make_mesh(pcod_2011, c("X", "Y"), cutoff = 20)
fit <- sdmTMB(density ~ s(depth, k = 5), data = pcod_2011, mesh = mesh, time = "year",
              family = delta_gamma(type = "poisson-link"), spatiotemporal = "iid")
sanity(fit)
grid <- replicate_df(qcs_grid, "year", unique(pcod_2011$year))
get_index(fit, newdata = grid, area = 4)
```

Coordinates should be in km (UTM), and `area` is the cell area in your units. `get_index()` and `get_index_split()` both bias-correct by default.

Other 1.2.0 changes: the poisson-link families are `delta_gamma(type = "poisson-link")` and `delta_lognormal(type = "poisson-link")`. `extract_mcmc()` and `add_barrier_mesh()` live in sdmTMBextra. Name every argument after `family`, because their order moved. `sdmTMB_cv()` scores with `predictive = "mle-mvn"`, so compare with older runs through `sum_loglik_mle_eb`. Standard errors from `predict()` are link scale only; use `nsim` for the response scale. RTMB is the default backend, and `sdmTMBcontrol(backend = "tmb")` restores the old one.

Docs: https://sdmtmb.github.io/sdmTMB/
