---
name: smooth
description: smooth, the ADAM family of state-space forecasting models in R. Use when forecasting intermittent counts or demand, or when code calls is.oes() or stores oes objects.
license: CC0-1.0
metadata:
  package: cran:smooth
  version: "4.5.2"
  checked: "2026-12-23"
  example: ran
---

For series with many zeros give `adam()` an `occurrence` model. Since 4.4.5 it fits that part with `om()`, whose result has classes `om`, `adam`, `smooth` and `occurrence`. Test for it with `is.om()`; `is.oes()`, `is.oesg()`, `oes_old()` and `oesg_old()` were removed in 4.5.0, and stored objects of class `oes` no longer print or forecast. `oes()` remains as a wrapper that returns an `om` object. `auto.om()` selects the occurrence type and orders.

`initial` has defaulted to `"backcasting"` since 4.3.0, and the default smoother and degrees of freedom changed again later, so information criteria from old versions do not compare with new ones. Pass numeric data to `om()`; a logical vector raises an error. Functions such as `tbats()` described on GitHub belong to the unreleased 4.6.0.

```r
# install.packages("smooth")
library(smooth)

y <- ts(rpois(120, 0.6), frequency = 7)
m <- adam(y, "MNN", occurrence = "odds-ratio", h = 14, holdout = TRUE)
is.om(m$occurrence)
forecast(m, h = 14, interval = "prediction")
```

Docs: https://openforecast.org/adam/
