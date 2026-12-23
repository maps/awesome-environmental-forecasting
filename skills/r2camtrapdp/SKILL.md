---
name: r2camtrapdp
description: R2camtrapdp, R package that turns spreadsheets into Camtrap DP packages. Use when publishing camera-trap or acoustic tables as Camtrap DP, or checking a package against its schema in R.
license: CC0-1.0
metadata:
  package: cran:R2camtrapdp
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("R2camtrapdp")`. Two traps in 2.1.0: `tz` defaults to `"Asia/Tokyo"` in the `create_*()` functions, and `set_st()` writes latitude before longitude, which schema validation does not catch. The code below handles both.

```r
library(R2camtrapdp); data(Idep)
dep <- with(Idep, create_deployments(deploymentID = deploymentID, latitude = latitude,
  longitude = longitude, deploymentStart_date = startDate, deploymentStart_time = startTime,
  deploymentEnd_date = endDate, deploymentEnd_time = endTime, tz = "Asia/Tokyo"))
dp <- R6_CamtrapDP$new(version = "1.0.2", title = "My survey", description = "Example")
dp$set_deployments(dep)
dp$set_st()
dp$spatial$coordinates <- dp$spatial$coordinates[, , 2:1, drop = FALSE]
dp$spatial$bbox <- dp$spatial$bbox[c(2, 1, 4, 3)]
dp$out_camtrapdp(write = TRUE, directory = file.path(tempdir(), "pkg"))
```

Set `tz` to where the cameras stood. Drop the two swap lines once a release later than 2.1.0 is installed, because the development version fixes the order.

A full package also needs `dp$add_contributors()`, `dp$add_license()`, `dp$set_project()`, `dp$set_media()` and `dp$set_observations()`. In 2.1.0 `create_observations()` stops when different rows share an `observationID`, and media-level rows need a `mediaID`. `dp$check_relations()` checks keys between tables. `dp$validate_frictionless()` needs Python with `frictionless`.

Docs: https://github.com/kfukasawa37/R2camtrapdp
