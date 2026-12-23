---
name: nwsrfsr
description: nwsrfsr, R wrappers for the US river forecast models SAC-SMA, SNOW-17, unit hydrograph and Lag-K. Use when running or calibrating the National Weather Service models from R.
license: CC0-1.0
metadata:
  package: cran:nwsrfsr
  version: "1.0.3"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("nwsrfsr")`. It wraps the original Fortran used by the Northwest River Forecast Center. The Python version is `nwsrfspy`.

```r
library(nwsrfsr)
run <- load_example("NRKW1")                # full chain on a bundled basin
plot(run$sim, type = "l")                   # flow in cfs

dt_hours <- 6
forcing <- fa_nwrfc(dt_hours, nrkw1_forcing, nrkw1_pars)   # adds potential ET
flow <- sac_snow_uh(dt_hours, forcing, nrkw1_pars)         # cfs
states <- sac_snow_states(dt_hours, forcing, nrkw1_pars)
```

Forcing is a named list with one data frame per zone: `year`, `month`, `day`, `hour`, `map_mm`, `mat_degc`, `ptps` (fraction falling as snow). Parameters are a long table with `name`, `type`, `zone` and `value`. `nwsrfs_run()` reads a whole calibration folder.

In 1.0.3, the current CRAN release, `forcing_adj = FALSE` has no effect; 1.0.4 fixes it. GitHub already has 1.1.1. From 1.1.0 the default of `shift_sf` is FALSE where it was TRUE, which moves local flow by one time step, so set it explicitly.

Docs: https://noaa-nwrfc.github.io/nwsrfs-hydro-models/r/
