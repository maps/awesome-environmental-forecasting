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

Version 1.0.0 mishandles solar radiation. ERA5-Land stores it as a running sum that restarts at 00 UTC, and `netcdf_to_csv()` divides that sum by one hour, giving values in the thousands of W/m². Take hourly differences first, as below; on the bundled site the correlation with the tower rises from 0.39 to 0.87. Precipitation (`tp`) is also a running sum and is only converted to mm. Air temperature needs no fix.

`download_ERA5()` needs a free Climate Data Store key and `get_land_sea_mask()`; AmeriFlux files need an AmeriFlux account. In `blend_ERA5_Flux()`, "lm" fills only the gaps, while "replace" overwrites the whole tower series, and "automatic" falls back to "replace" when under half the tower values exist.

```r
library(ERA5Flux)
ex <- function(...) system.file("extdata", ..., package = "ERA5Flux")
netcdf_to_csv(ex("example_path_to_ERA5_download_folder"), tempdir(), "US_GL2", 46.7167, -87.4)
csv <- file.path(tempdir(), "US_GL2_2024_2025_ssrd.csv")
era <- read.csv(csv, colClasses = c(time = "character"))
inc <- c(NA, diff(era$ssrd))
era$ssrd <- ifelse(inc < 0, era$ssrd, inc)
write.csv(era, csv, row.names = FALSE)
flux <- ex("example_AmeriFlux", "AMF_US-GL2_BASE-BADM_2-5", "AMF_US-GL2_BASE_HH_2-5.csv")
m <- merge_ERA5_Flux(flux, csv, varname_FLUX = "SW_IN", varname_ERA5 = "ssrd")
filled <- blend_ERA5_Flux(m, varname_FLUX = "SW_IN", varname_ERA5 = "ssrd", blending_rule = "lm")
```

Docs: https://github.com/Malone-Disturbance-Ecology-Lab/ERA5Flux
