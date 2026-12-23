---
name: spconform
description: spconform, R conformal prediction intervals for spatial and space-time data. Use when putting intervals on kriging, interpolation or areal predictions from sf, sp or coordinate data.
license: CC0-1.0
metadata:
  package: cran:spconform
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

spconform covers point-referenced data (`scp_geostatistical()`, `scp_fit()`) and areal data (`scp_areal()`). Since 0.2.0 it accepts sf, sp or a data frame with `coords`, takes the response as a column name, and separates fitting from prediction, so one fit serves many locations and levels.

```r
# install.packages("spconform")
library(spconform)
data(meuse, package = "sp")
meuse$logz <- log(meuse$zinc)
i <- sample(nrow(meuse), 108)
fit <- scp_fit(meuse[i, ], "logz", coords = c("x", "y"), method = "idw")
out <- predict(fit, newdata = meuse[-i, ], alpha = 0.1)   # out$pred, out$lower, out$upper
coverage_report(out, meuse$logz[-i])
```

Built-in predictors are `"trend"` (default), `"idw"`, `"gam"` and `"mean"`. For your own model in `scp_fit()` pass `pred_fun = function(s_train, y_train, s_new)`, which returns predictions at `s_new`. Half the data calibrates the intervals (`split = 0.5`); set `seed` to fix the split. For polygons, `scp_areal(nc, response = "SID74")` builds the neighbours from sf, or give an spdep `nb` or `listw`.

Docs: https://amjed-droid.github.io/spconform/
