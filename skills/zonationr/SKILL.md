---
name: zonationr
description: ZonationR, an R package that writes, runs and reads Zonation 5 analyses. Use when ranking landscapes for conservation with Zonation from a script instead of its graphical interface.
license: CC0-1.0
metadata:
  package: cran:ZonationR
  version: "1.0.1"
  checked: "2026-12-23"
  example: read
---

Install with `install.packages("ZonationR")`, and install the Zonation 5 program separately from https://zonationteam.github.io/Zonation5/ (Windows or Linux).

```r
library(ZonationR)
setwd("variant1")                                   # one folder per analysis variant
feature_list(spp_file_dir = "biodiversity", weight = c(1, 2))   # one weight per raster
settings_file(feature_list_file = "feature_list.txt")
command_file(zonation_path = "/opt/zonation5", flags = "w", marginal_loss_mode = "CAZ2")
run_command_file(getwd())
priority_map(dir = ".")
feature_curves(dir = ".")
```

The first three calls write plain files into the working directory: `feature_list.txt`, `settings_file.z5` and `command_file.sh` (`.cmd` on Windows). Weights are ignored unless `flags` contains `w`. Keep one command file per folder, because `run_command_file()` stops if it finds two.

On Linux the script calls `zonation5` from `zonation_path`, so that must be the folder holding an executable of that name; rename or link the AppImage. `priority_map()` treats coordinates as longitude and latitude, so its axes and scale bar are wrong for a projected raster; plot `output/rankmap.tif` with terra instead.

Docs: https://thiago-cav.github.io/ZonationR/
