---
name: gllvmtmb
description: gllvmTMB, an R package for latent-variable models of many species or traits at once. Use when estimating species or trait correlations, ordinations or joint species distributions from wide or long data.
license: CC0-1.0
metadata:
  package: cran:gllvmTMB
  version: "0.9.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("gllvmTMB")`; on Linux it also builds sf, so GDAL, GEOS, PROJ and udunits2 headers are needed. The formula names the responses on the left with `traits()` and the shared axes with `latent()`.

```r
library(gllvmTMB)
set.seed(1); id <- factor(rep(1:30, each = 3)); z <- rnorm(30)[id]
df <- data.frame(id, t1 = 0.8 * z + rnorm(90, sd = 0.5), t2 = 0.5 * z + rnorm(90, sd = 0.5),
                 t3 = -0.3 * z + rnorm(90, sd = 0.5))
fit <- gllvmTMB(traits(t1, t2, t3) ~ 1 + latent(1 | id, d = 1), data = df, unit = "id")
check_gllvmTMB(fit)
extract_Sigma_table(fit, level = "unit")
extract_correlations(fit, tier = "unit", entries = "all")
```

`latent()` already includes a trait-specific variance for each response; use `indep()` alone for a diagonal baseline. For stacked data write `value ~ 0 + trait + latent(0 + trait | unit, d = 2)` and pass `trait = "trait", unit = "unit"`.

Interpret Sigma or the correlations, because raw loadings depend on rotation. The authors call the package experimental and have not confirmed interval coverage in general. Read the result of `check_gllvmTMB()` before reporting a fit.

Docs: https://itchyshin.github.io/gllvmTMB/
