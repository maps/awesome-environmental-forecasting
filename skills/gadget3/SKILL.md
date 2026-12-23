---
name: gadget3
description: gadget3, an R package that builds age-length fish population models and compiles them with TMB. Use when writing or fitting a gadget model, or when gadget3 fails to compile or old projection code breaks.
license: CC0-1.0
metadata:
  package: cran:gadget3
  version: "1.1-0"
  checked: "2026-12-23"
  example: ran
---

Version 1.1-0 fails to compile weight-length models against RcppEigen 0.5, on CRAN since 3 December 2026 (`no matching function for call to ... pow`). The example below fails that way on a fresh install. Install the older RcppEigen first, until the next gadget3 release: `install.packages("remotes"); remotes::install_version("RcppEigen", "0.3.4.0.2")`.

```r
library(gadget3)
fish <- g3_stock("fish", seq(10, 100, 10)) |> g3s_livesonareas(g3_areas("IXa")) |> g3s_age(1L, 5L)
cpp <- g3_to_tmb(list(
  g3a_time(2000L, 2004L, step_lengths = c(3L, 3L, 3L, 3L)),
  g3a_naturalmortality(fish), g3a_initialconditions_normalcv(fish), g3a_age(fish),
  g3l_abundancedistribution("abundance", data.frame(year = 2000:2004, number = 100),
    stocks = list(fish), function_f = g3l_distribution_sumofsquares())))
p <- attr(cpp, "parameter_template") |> g3_init_val("fish.Linf", 100) |>
  g3_init_val("fish.K", 0.3) |> g3_init_val("fish.M.#", 0.15) |>
  g3_init_val("fish.init.scalar", 200, lower = 1, upper = 1000)
tmb <- g3_tmb_adfun(cpp, p)
```

`tmb` goes to `optim()` with `g3_tmb_lower(p)` and `g3_tmb_upper(p)`. A parameter is estimated only if its `optimise` is `TRUE`, which `g3_init_val()` sets when you give both `lower` and `upper`. `g3_to_r()` takes the same actions and runs without a compiler.

In 1.1-0 the close-kin likelihood is `g3l_ckmr_po()`. The AR1 projections take `from_year_f` and `to_year_f` in place of `lastx_f`.

Docs: https://gadget-framework.github.io/gadget3/
