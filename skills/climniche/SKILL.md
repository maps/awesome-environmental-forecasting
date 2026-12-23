---
name: climniche
description: climniche, an R package that measures how far future climate moves from a species' current climatic niche. Use when ranking sites or periods by climate exposure for one species, without fitting an SDM.
license: CC0-1.0
metadata:
  package: cran:climniche
  version: "0.3.8"
  checked: "2026-12-23"
  example: ran
---

Reach for climniche when you have current and future climate layers plus a map of where the species is now (records, range or suitability) and want exposure for each cell. It reports `climate_change_amount` (size of the change), `niche_distance_change` (negative means towards the species' average climate), `climate_reconfiguration`, and `niche_boundary_exceedance` (distance beyond the niche boundary, zero inside it). The boundary encloses 95% of the current range by default, so 5% of current cells already lie outside it; change that with `boundary`.

Use `fit_climniche_terra()` for `SpatRaster`, `fit_climniche_raster()` for raster objects and `fit_climniche()` for matrices. By default the fit drops near-constant variables and those correlated above 0.95; set `preprocess = FALSE` to keep all. For several periods use `fit_climniche_series()`, which holds the reference fixed.

The website and GitHub describe 0.3.10. CRAN 0.3.8 still has an indexing error: when some projected values fall below the smallest current value, `niche_percentile()` gives cells the wrong percentile without an error. The GitHub version fixes it.

```r
install.packages("climniche")
library(climniche)
sim <- simulate_climniche()
fit <- fit_climniche(current = sim[["current"]], future = sim[["future_away"]],
                     occupied = sim[["occupied"]], sensitivity = sim[["sensitivity"]])
climniche_summary(fit)
# rasters: fit_climniche_terra(current = cur, future = fut, occupied = occ)
```

Docs: https://bohao0813.github.io/climniche/
