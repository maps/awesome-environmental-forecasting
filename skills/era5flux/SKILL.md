---
name: era5flux
description: ERA5Flux, an R package that downloads ERA5-Land for AmeriFlux tower sites, aligns the two and fills tower gaps. Use when gap-filling air temperature, solar radiation or precipitation at a flux tower.
license: CC0-1.0
metadata:
  package: cran:ERA5Flux
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 1.0.0 mishandles solar radiation. ERA5-Land stores it as a running sum that restarts at 00 UTC, and `netcdf_to_csv()` divides that sum by one hour, giving values in the thousands of W/m². Take hourly differences and move them to the start of the hour first, as below; on the bundled site the correlation with the tower rises from 0.39 to 0.90. Precipitation (`tp`) is also a running sum and is only converted to mm, so it needs the same steps. ERA5 times are converted to local clock time with daylight saving, and `merge_ERA5_Flux()` matches them to tower times as written. AmeriFlux uses standard time all year, so where clocks change, every variable is an hour off in summer.

`download_ERA5()` needs a free Climate Data Store key and `get_land_sea_mask()`; AmeriFlux files need an AmeriFlux account. `blend_ERA5_Flux()` writes to a new column ending in `_f` and keeps the original. There, "lm" fills only the gaps, "replace" uses ERA5 for every row, and "automatic" falls back to "replace" when under half the tower values exist.

```r
library(ERA5Flux)
ex <- function(...) system.file("extdata", ..., package = "ERA5Flux")
netcdf_to_csv(ex("example_path_to_ERA5_download_folder"), tempdir(), "US_GL2", 46.7167, -87.4)
csv <- file.path(tempdir(), "US_GL2_2024_2025_ssrd.csv")
era <- read.csv(csv, colClasses = c(time = "character"))
inc <- c(NA, diff(era$ssrd))
inc <- ifelse(inc < 0, era$ssrd, inc)
era$ssrd <- c(inc[-1], NA)            # ERA5 stamps the end of the hour, the tower the start
write.csv(era, csv, row.names = FALSE)
flux <- ex("example_AmeriFlux", "AMF_US-GL2_BASE-BADM_2-5", "AMF_US-GL2_BASE_HH_2-5.csv")
m <- merge_ERA5_Flux(flux, csv, varname_FLUX = "SW_IN", varname_ERA5 = "ssrd")
filled <- blend_ERA5_Flux(m, varname_FLUX = "SW_IN", varname_ERA5 = "ssrd", blending_rule = "lm")
```

Docs: https://github.com/Malone-Disturbance-Ecology-Lab/ERA5Flux
