---
name: animotum
description: aniMotum, state-space models that clean and regularise animal tracks from Argos, GPS or light loggers. Use when filtering error-prone tracks, estimating move persistence, or fitting several animals together.
license: CC0-1.0
metadata:
  package: r-universe:ianjonsen/aniMotum
  version: "1.3-0"
  checked: "2026-12-23"
  example: ran
---

Version 1.3-0 fits animals jointly. `model = "jmp"` fits move persistence with one set of error parameters for all tracks, while movement variance differs by animal around a group mean. `"jcrw"` is the joint correlated random walk. `share_control()` picks what is shared. A joint fit has one AICc for the whole group, so compare it with other joint fits.

Three changes affect results. `projection = "auto"` chooses a conformal projection for the data; the default is still Mercator, which distorts distance at high latitude. `sf` input keeps its own projection. The `crw` and `mp` models can break persistence across long gaps with `ssm_control(gap.thresh = )`, in hours, which is off by default. Mark seal haulouts with `ho = 1` to hold the animal nearly still.

It is on R-universe, not CRAN, and needs R 4.5.2 or newer.

```r
# install.packages("aniMotum", repos = c("https://ianjonsen.r-universe.dev", "https://cloud.r-project.org"))
library(aniMotum)
fit <- fit_ssm(sese, vmax = 4, model = "jmp", time.step = 24,   # sese: bundled seal tracks
               projection = "auto", control = ssm_control(verbose = 0))
summary(fit)
grab(fit, "predicted")   # lon, lat, x, y, standard errors, g = move persistence
```

Docs: https://ianjonsen.github.io/aniMotum/
