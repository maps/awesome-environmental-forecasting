---
name: scenfire
description: scenfire, R selection of simulated fire perimeters that match a target fire-size distribution. Use when turning a large set of fire-spread simulations into burned-area scenarios or annual burn probability.
license: CC0-1.0
metadata:
  package: cran:scenfire
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

scenfire picks events from simulations you already have (it reads FLP20 flame-length files from FConstMTT with `flp20_to_df()`); it does not spread fire. `surface_threshold` multiplies `reference_surface` (mean annual burned area), so it is about the number of years to simulate, although the help page says 0 to 1. `check_fire_data()` returns a suitable value.

`select_events()` starts its own workers and exports variables by name from the global environment, so in 0.1.0 your objects must be called exactly `event_probabilities`, `target_hist` and `bins`, at top level, with an `event_surfaces` object present.

```r
# install.packages("scenfire")
library(scenfire)
hist_sizes <- floor(fit_powerlaw(n = 500, alpha = 2, xmin = 10, xmax = 10000))
event_surfaces <- fit_powerlaw(n = 10000, alpha = 2, xmin = 10, xmax = 10000)
event_surfaces <- event_surfaces[event_surfaces < max(hist_sizes) * 1.1]
event_probabilities <- runif(length(event_surfaces))
target <- build_target_hist(num_bins = 10, sizes = hist_sizes, event_surfaces = event_surfaces)
target_hist <- target$target_hist; bins <- target$bins
years <- check_fire_data(hist_sizes, event_surfaces, n_years = 100)
sel <- select_events(event_surfaces, event_probabilities, target_hist, bins,
  reference_surface = sum(hist_sizes) / 100, surface_threshold = years, tolerance = 0.1, max_it = 2)
str(sel$surface_index)   # rows of the chosen perimeters
```

`tolerance` must be given but has no effect; check `sel$final_discrepancy` yourself. The worker processes stay open afterwards; restart R to clear them.

Docs: https://cran.r-project.org/web/packages/scenfire/vignettes/select-events.html
