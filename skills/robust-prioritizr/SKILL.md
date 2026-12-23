---
name: robust-prioritizr
description: robust.prioritizr, an R add-on to prioritizr for uncertain inputs. Use when a reserve plan must meet its targets across several climate projections or species distribution models.
license: CC0-1.0
metadata:
  package: cran:robust.prioritizr
  version: "1.1.0"
  checked: "2026-12-23"
  example: ran
---

Version 1.1.0 does not work with prioritizr 9. The minimum set objective fails the presolve check, and the shortfall objective stops with a `Dimnames` error. Both run with prioritizr 8.1.0.

```r
# install.packages("robust.prioritizr"); remotes::install_version("prioritizr", "8.1.0")
library(prioritizr); library(robust.prioritizr)
pu <- get_sim_pu_raster(); features <- get_sim_features()   # 5 layers
groups <- c("A", "A", "B", "B", "B")                        # layers of one species share a name
p <- problem(pu, features) |>
  add_robust_min_set_objective() |>
  add_constant_robust_constraints(groups = groups, conf_level = 0.9) |>
  add_relative_targets(0.1) |> add_binary_decisions() |>
  add_default_solver(verbose = FALSE)
s <- solve(p)
```

Enter each alternative projection as its own feature. `conf_level` is the share of a group's alternatives that must meet the target; 1 is the strictest and the default. Targets within a group are averaged unless you set `target_trans` to `"min"`, `"max"` or `"none"`.

`add_robust_min_shortfall_objective(budget = )` spends a fixed budget instead. `add_variable_robust_constraints()` gives each group its own confidence level. On prioritizr 9, `solve(p, force = TRUE)` returns a solution for the minimum set objective only.

Docs: https://github.com/frankiecho/robust.prioritizr
