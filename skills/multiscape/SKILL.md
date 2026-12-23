---
name: multiscape
description: multiscape, an R package for exact spatial planning with several management actions and objectives. Use when deciding which action goes where, or tracing trade-offs between cost, benefit and fragmentation.
license: CC0-1.0
metadata:
  package: cran:multiscape
  version: "1.4.2"
  checked: "2026-12-23"
  example: ran
---

Prefer it to prioritizr when each site can receive different actions. It installs no solver, so add one: `install.packages(c("multiscape", "Rsymphony"))` with the SYMPHONY system library, or gurobi, Rcplex or rcbc.

```r
library(multiscape)
sim <- load_sim_multiaction()
s <- create_problem(pu = sim$planning_units, features = sim$features, dist_features = sim$dist_features, cost = "cost") |>
  add_actions(sim$actions, cost = sim$action_costs) |>
  add_effects(sim$effect_assumptions) |>
  add_constraint_action_cardinality(count = 1, sense = "max") |>
  add_constraint_targets_relative(0.05) |> add_spatial_boundary(name = "boundary") |>
  add_objective_min_cost(include_pu_cost = FALSE, alias = "cost") |>
  add_objective_min_fragmentation_action(relation_name = "boundary", alias = "frag") |>
  set_method_weighted_sum(aliases = c("cost", "frag"), runs = set_runs_manual(data.frame(weight_cost = 1, weight_frag = c(0, 0.5)))) |>
  set_solver_symphony(time_limit = 60) |> solve()
get_objectives(s, format = "wide"); get_actions(s); get_targets(s)
```

Effect tables need exactly one of the columns `effect`, `outcome` or `relative_change`; the older `delta` form is deprecated. Use `add_objective_max_effect()`, which counts losses as well as gains, in place of `add_objective_max_benefit()`. Configure the solver once per problem. Other methods are `set_method_epsilon_constraint()` and `set_method_augmecon()`.

Docs: https://josesalgr.github.io/multiscape/
