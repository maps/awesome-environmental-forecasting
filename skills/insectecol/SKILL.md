---
name: insectecol
description: insectecol, an R package for insect life tables, bioassays and thermal development. Use when computing two-sex life-table parameters, LC50 values, degree-day constants or emergence dates.
license: CC0-1.0
metadata:
  package: cran:insectecol
  version: "1.1.2"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("insectecol")`. The `_analyze()` functions take columns from R and write nothing to disk; `lifeTable_calculate()` and `lc50_export_auto()` process folders of csv files into Excel.

```r
library(insectecol)
d <- read.csv(system.file("extdata", "lifetable_example.csv", package = "insectecol"))
lt <- lifeTable_analyze(stages = d[2:8], adult_days = d$Adult, sex = d$gender, oviposition = d[, 11:17])
lt$results[c("N", "R0", "lambda")]
g <- read.csv(system.file("extdata", "gdd_example.csv", package = "insectecol"))
dd <- gdd_analyze(temp = g$temp, duration = g$duration, group = g$stage)
dd$fit$results    # C is the threshold temperature, K the degree-days
lc <- lc50_analyze(concentration = c(1, 2, 4, 8, 16), tested = rep(30, 5),
                   dead = c(3, 8, 15, 22, 28), method = "probit")
```

Sex is `"F"`, `"M"` or `"N"` for insects that died before adulthood. `lc50_analyze()` defaults to `method = "traditional"`, a plain regression, so ask for `"probit"`. Set `lc = 0.9` for an LC90.

`gdd_analyze(model = "auto")` picks among linear and curved models by AICc, but the curved ones return `NA` for `K`. Keep the default linear model when you need degree-days, and fit curves only with more than about six temperatures.

Docs: https://github.com/SeaGhost-0/insectecol
