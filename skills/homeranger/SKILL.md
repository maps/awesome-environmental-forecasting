---
name: homeranger
description: HomeRangeR, an R package that predicts vertebrate home-range size from body mass. Use when a species has no tracking data and you need a first estimate for a bird, mammal, fish, lizard, snake or turtle.
license: CC0-1.0
metadata:
  package: cran:HomeRangeR
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("HomeRangeR")`. It estimates a species mean from published allometries; it does not analyse tracking data.

```r
library(HomeRangeR)
r <- predict_home_range(12, "mammals", environment = "terrestrial", trophic_level = "carnivorous")
r$estimated_home_range   # 2.35
r$response_unit          # "km2"
r$model_used             # "mammals | terrestrial | carnivorous"
r$note
predict_home_range(c(1, 2), "birds")$estimated_home_range
```

Mass is in kilograms and may be a vector. The result is a list. Read `response_unit` every time: river fishes come back as a length in km, lake and marine fishes and all other groups as km2. For fishes give `"river"`, `"lake"` or `"marine"`; with `"freshwater"` or no environment the unit is left as km or km2.

When no model exists for the combination you ask for, the function uses a coarser one. Check `model_used` and `note`. Always give `environment` with `trophic_level`; without it the result has no model (`NA | NA | NA`). Snakes and turtles take a foraging mode (`"active"`, `"ambush"`, `"mixed"`) there. Amphibians are not covered.

The returned intervals describe the slope and intercept, not the prediction. R2 can be low (0.26 for all birds), so treat a value as an order of magnitude.

Docs: https://cran.r-project.org/package=HomeRangeR
