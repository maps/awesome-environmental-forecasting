---
name: camtrapr
description: camtrapR, R package for camera-trap records, detection histories and occupancy models. Use when building occupancy input from camera traps, reading Camtrap DP into R, or simulating camera-trap data.
license: CC0-1.0
metadata:
  package: cran:camtrapR
  version: "3.1.1"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("camtrapR")`; R 4.1 or newer is required. Version 3.1.0 (July 2026) renamed `readcamtrapDP()` to `readCamtrapDP()` and removed the old name. The reader now runs on the `camtrapdp` package. The same release added `simulateCamtrapData()`, which gives you test data with no photos.

```r
library(camtrapR)
sim <- simulateCamtrapData(nStations = 10, nSpecies = 3, seed = 1)
camop <- cameraOperation(sim$camtraps, stationCol = "Station", setupCol = "Setup_date",
                         retrievalCol = "Retrieval_date", dateFormat = "ymd")
dh <- detectionHistory(sim$recordTable, species = sim$recordTable$Species[1],
                       camOp = camop, occasionLength = 7, day1 = "station",
                       timeZone = "UTC")
dh$detection_history; dh$effort
```

Pass `timeZone` to `detectionHistory()` explicitly. Its result is a list, with the matrix in `detection_history` and trap effort in `effort`. Since 3.1.0 record tables, camera operation matrices and detection histories carry the classes `records`, `camOp` and `detHist`, which only change how they print and plot; they are still a data frame, a matrix and a list.

`surveyDashboard()` opens an app for the same workflow. It now requires a coordinate system for uploaded CSV files.

Docs: https://jniedballa.github.io/camtrapR/
