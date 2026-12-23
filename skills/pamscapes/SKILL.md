---
name: pamscapes
description: PAMscapes, R summaries and plots for passive acoustic monitoring soundscapes and detections. Use when plotting hybrid millidecade or octave levels, detection timelines with effort, or loading Makara exports.
license: CC0-1.0
metadata:
  package: cran:PAMscapes
  version: "0.17.2"
  checked: "2026-12-23"
  example: ran
---

Load soundscape files (MANTA NetCDF, CSV or a data frame) with `loadSoundscapeData()` and detections with `loadDetectionData()`, then plot or bin.

Since 0.17.2 a Makara export loads both `DETECTED` and `NOT_DETECTED` rows. Filter on `detectedFlag`, or set `detectedValues`, before counting. With `source = "csv"` always set `detectedValues`: without it the flag column is dropped and non-detections count as detections. The plotting functions take `detectedValue`, `effort` and `matchEffort` to separate absence from missing effort.

```r
# install.packages("PAMscapes")
library(PAMscapes)
det <- data.frame(UTC = rep(seq(as.POSIXct("2026-01-01", tz = "UTC"), by = "hour", length.out = 48), 2),
                  species = rep(c("finw", "blwh"), each = 48),
                  detectedFlag = rep(c("DETECTED", "NOT_DETECTED"), 48))
hits <- loadDetectionData(det, source = "csv", detectionType = "presence",
                          columnMap = list(UTC = "UTC", species = "species"),
                          presenceDuration = "1hour", detectedValues = "DETECTED")
table(hits$species)
```

`source` defaults to `"makara"`, so name `"csv"` for other tables. `plotPSD()` takes one data frame since 0.15.0. `createOctaveLevel()` stops if a hybrid millidecade band is missing between the lowest and highest in your data, and returns only the octaves those bands cover. `runSoundscapeExplorer()` and `runDetectionExplorer()` open interactive apps.

Docs: https://cran.r-project.org/package=PAMscapes
