---
name: multisa
description: multiSA, an R package for age-structured assessment of several fish stocks caught together, fitted with RTMB. Use when catches mix stocks and you have stock composition, tag or close-kin data to separate them.
license: CC0-1.0
metadata:
  package: cran:multiSA
  version: "0.5.0"
  checked: "2026-12-23"
  example: read
---

Install with `install.packages("multiSA")`. You fill an S4 `MSAdata` object by hand; the package has no example data set, so read `help("MSAdata-class")` for the slots and array dimensions. Then the fit is always these four calls.

```r
library(multiSA)
MSAdata <- check_data(MSAdata)
tmb_list <- make_parameters(MSAdata)
parameters <- check_parameters(tmb_list$p, tmb_list$map, MSAdata = MSAdata)
fit <- fit_MSA(MSAdata, parameters, map = tmb_list$map, random = tmb_list$random)
report(fit)                 # Markdown report of estimates and residuals
ret <- retrospective(fit)
summary(ret)                # Mohn's rho
```

Ages start at zero, so `na` classes end in a plus group at `na - 1`. `Fmax` is per season. Movement is off unless you set `est_mov = "dist_random"` or `"gravity_fixed"` in `make_parameters()`.

Refit seasonal models with movement made before 0.4.0. Movement was applied one season late, and the fix came in three steps: tag predictions in 0.2.0, the population in 0.3.0 and the equilibrium distribution in 0.4.0. In 0.5.0 the selectivity options `"B"` and `"SB"` became `"total"` and `"mature"`.

Docs: https://blue-matter.github.io/multiSA/
