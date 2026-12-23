---
name: phenophaser
description: PhenoPhaseR, R scripts that map crop phase dates across Germany at 1 km from weather-service observations and growing degree days. Use when you need gridded sowing, heading or harvest dates for a German crop.
license: CC0-1.0
metadata:
  package: github:JKI-GDM/PhenoPhaseR
  version: "1.9.1"
  checked: "2026-12-23"
  example: read
---

This is a set of scripts, with no package to install. The default GitHub branch holds only a workflow file, so clone a release tag. Edit the paths and the crop at the top of `PhenoPhaseR.R`, then source it.

Crops and phases use the German Weather Service's numeric codes: `plant <- 202` is winter wheat, 215 is maize, and `target_phases` lists the phases to map. The driver also expects three inputs in `data_dir` that the clone lacks: station coordinates (`PHENO_STATION_EPSG31467.shp`), a 1 km elevation grid (`DGM1000_EPSG25832.asc`) and daily mean temperature (`tmit_YYYY.csv`). Outputs are GeoTIFFs of day of year with an uncertainty layer. Accuracy columns named `cv_*` come from one held-out split, and the critical-day metrics are scored on the data used to fit them.

```bash
git clone --branch v1.9.1 --depth 1 https://github.com/JKI-GDM/PhenoPhaseR ~/PhenoPhaseR
# in ~/PhenoPhaseR/PhenoPhaseR.R set:
#   function_dir  <- "~/PhenoPhaseR/function/"
#   data_dir      <- "~/PhenoPhaseR/data/"
#   plant         <- 202
#   target_phases <- c(10, 12, 15, 18, 19, 21, 24)
Rscript ~/PhenoPhaseR/PhenoPhaseR.R
```

Docs: https://github.com/JKI-GDM/PhenoPhaseR/blob/v1.9.1/README.md
