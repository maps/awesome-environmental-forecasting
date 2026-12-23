---
name: physmove
description: PhysMove, an R package of movement and space-use metrics from statistical physics. Use when computing displacement scaling, step-length distributions, radius of gyration, entropy or predictability from satellite tracks.
license: CC0-1.0
metadata:
  package: cran:PhysMove
  version: "1.2.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("PhysMove")` (R 4.4 or later). Every function takes the same data frame, with exactly four columns in this order: `ref` (a numeric id), `lon`, `lat` (decimal degrees) and `day` (POSIXct).

```r
library(PhysMove)
data(tracks)
checkTracks(tracks)
rms(tracks)$lm                       # slope is the displacement scaling exponent
disp <- calcDisp(tracks, max_hr = 24)
gyrationRad(tracks)                  # km, one row per animal
ent <- entropy(tracks)
pred <- predictability(tracks, ent)
```

Convert ids to integers first. A character id stops most functions, but `entropy()` runs and returns `NA` ids with only a warning. `rms()` slopes near 0.5 mean diffusive movement and near 1 mean straight travel.

`fitDist()` and `compDist()` fit and rank step-length distributions; pass the `calcDisp()` result. `fitDist()` and `plotDispPDF()` normalise displacements by default; set `normalise = FALSE` to work in km. `infomapCommunities()` needs three things CRAN does not install: the infomapecology and emln packages from GitHub and the standalone Infomap program.

Docs: https://github.com/HannahCalich/PhysMove
