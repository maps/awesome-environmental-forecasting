---
name: toeclim
description: toeclim, an R package that finds the year a climate change signal emerges from natural variability, with bootstrap uncertainty. Use when an annual series or ensemble needs a time of emergence.
license: CC0-1.0
metadata:
  package: cran:toeclim
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Input is one value per year, evenly spaced; `toe_annual()` and `toe_anomaly()` prepare monthly or daily data.

State the threshold with every result, since it moves the answer by decades: in the packaged example `k = 1` gives 1997, `k = 2` gives 2013 and `k = 3` gives 2026. `toe_sensitivity()` prints that table. Keep the default quadratic signal, or use `"loess"`; in the author's simulations a straight line emerged before the change began in 35% of series.

The default `sustain = "window"` accepts the first run of `persist` years above the threshold. Use `"end"` to require that it stays there to the end of the record. `toe` is `NA` when the signal never emerges. The bootstrap interval (90% by default) covers only replicates that emerged, so report `prob_emerged` beside it.

```r
# install.packages("toeclim")
library(toeclim)
fit <- toe_emerge(toe_example$member_01, toe_example$year,
                  baseline = c(1900, 1950), k = 2, persist = 5,
                  sustain = "end", n_boot = 200, seed = 1)
fit$toe                  # 2013
fit$boot$ci              # 1992 to 2023
fit$boot$prob_emerged
toe_sensitivity(toe_example$member_01, toe_example$year,
                baseline = c(1900, 1950))
```

Docs: https://cran.r-project.org/web/packages/toeclim/vignettes/introduction.html
