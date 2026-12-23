---
name: prioritizr
description: prioritizr, an R package for reserve design by integer programming. Use when selecting planning units to meet conservation targets at least cost, or updating prioritizr 8 code to version 9.
license: CC0-1.0
metadata:
  package: cran:prioritizr
  version: "9.0.2"
  checked: "2026-12-23"
  example: ran
---

Install a solver too: `install.packages(c("prioritizr", "highs"))`. Inputs are terra, sf, data frames or matrices. A `raster` or `sp` object is an error, so convert with `terra::rast()` or `sf::st_as_sf()`.

```r
library(prioritizr)
pu <- get_sim_pu_raster(); f <- get_sim_features()
one <- function(x, target) problem(pu, x) |> add_min_shortfall_objective(budget = 1500) |>
  add_relative_targets(target) |> add_binary_decisions()
mp <- multi_problem(keystone = one(f[[1:3]], 0.6), iconic = one(f[[4:5]], 0.4)) |>
  add_hier_approach(rel_tol = 0.1, verbose = FALSE) |>
  add_highs_solver(verbose = FALSE)
s <- solve(mp)
```

Version 9 adds `multi_problem()`. Pick `add_hier_approach()` for ranked objectives, or `add_wtd_sum_approach()` and `add_ref_point_approach()` for trade-offs.

Renamed: `add_max_utility_objective()` is `add_max_wtd_sum_objective()`, and `add_max_features_objective()` is `add_max_n_targets_met_objective()`. Neither favours cheaper solutions among ties any more; add `add_cost_penalties()` for that. `add_boundary_penalties()` takes `method`, not `formulation`, and rescales its automatic boundary data, so recalibrate old penalty values. Contiguity constraints need igraph installed.

The project's own index for agents: https://github.com/prioritizr/prioritizr/blob/HEAD/docs/llms.txt

Docs: https://prioritizr.net
