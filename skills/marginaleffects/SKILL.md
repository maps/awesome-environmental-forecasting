---
name: marginaleffects
description: marginaleffects, predictions, contrasts and slopes from fitted models in R. Use when you interpret a regression, GAM or Bayesian fit on the response scale, average effects over data, or port code that uses byfun.
license: CC0-1.0
metadata:
  package: cran:marginaleffects
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Use it to read a model on the response scale instead of from raw coefficients. `avg_predictions`, `avg_comparisons` and `avg_slopes` average over the data; `newdata = datagrid(...)` fixes the grid.

For a custom aggregate, pass a function to `hypothesis` that returns a data frame with `term` and `estimate`; `byfun` now raises an error, and `autodiff()` is gone. Contrasts between groups are formulas, such as `hypothesis = ~ pairwise`. `vcov = "stata"` means HC1 since 1.0.0, and `vcov = "unconditional"` adds the sampling variation of the covariates for `lm`, `glm`, `svyglm` and some `fixest` models, with an error for others. The Python package of the same name has its own version numbers.

```r
library(marginaleffects)
mod <- glm(am ~ hp * wt, data = mtcars, family = binomial)
avg_comparisons(mod, variables = list(hp = 50))
avg_predictions(mod, by = "cyl", hypothesis = ~ pairwise)
avg_slopes(mod, variables = "wt", vcov = "HC3")
avg_predictions(mod, by = "cyl", hypothesis = \(x)
  data.frame(term = "sum", estimate = sum(x$estimate)))
```

Install with `install.packages("marginaleffects")`. The project ships a fuller skill: https://github.com/vincentarelbundock/marginaleffects/blob/HEAD/skills/marginaleffects/SKILL.md

Docs: https://marginaleffects.com
