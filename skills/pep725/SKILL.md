---
name: pep725
description: pep725, an R package for checking and analysing Pan-European Phenology (PEP725) records. Use when computing phenological normals, anomalies, trends or outliers from station observations of plant phases.
license: CC0-1.0
metadata:
  package: cran:pep725
  version: "1.1.0"
  checked: "2026-12-23"
  example: ran
---

Data come in as a `pep` object from one of three places: `pep_import(path)` reads the CSV files you downloaded after registering at pep725.eu, `as.pep()` converts your own table, and `data(pep_seed)` is a small synthetic set for testing. `pep_download()` fetches a 64 MB synthetic set of 7.2 million rows. Synthetic data are for learning only.

A `pep` object is a `data.table`, and `day` holds the day of year. `pheno_normals()` defaults to 1991 to 2020 with at least 20 years per group, so set `period` and `min_years` for short series. Version 1.1.0 corrected `calc_thermal_units(method = "single_sine")`, which had returned too much warmth (about double when the base temperature sits midway between the day's minimum and maximum), and `pheno_trend_turning()`; rerun older results. Use `mann_kendall_z()`; the old name `kendall_tau()` is deprecated.

```r
library(pep725)
data(pep_seed)
s <- pep_seed[species == pep_seed$species[1]]
flags   <- pep_flag_outliers(s, by = c("s_id", "phase_id"), method = "30day")
quality <- pep_quality(s, by = c("s_id", "phase_id"))
normals <- pheno_normals(s, period = 1990:2015,
                         by = c("country", "phase_id"), min_years = 10)
print(normals)
```

Docs: https://github.com/matthias-da/pep725
