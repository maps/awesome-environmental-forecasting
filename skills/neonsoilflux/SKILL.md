---
name: neonsoilflux
description: neonSoilFlux, an R package that computes soil carbon dioxide flux at NEON sites from buried sensors by the gradient method. Use when you need half-hourly soil respiration at a NEON terrestrial site.
license: CC0-1.0
metadata:
  package: cran:neonSoilFlux
  version: "4.0.1"
  checked: "2026-12-23"
  example: ran
---

Downloads need a free NEON API token. Store it with `neon_api_token("YOUR_TOKEN", install = TRUE)` or in the environment variable `NEON_TOKEN`; without one, `acquire_neon_data()` stops. Each call fetches one site and one month, given as "YYYY-MM".

`compute_neon_flux()` returns one row per half hour and sensor plot (`horizontalPosition`). Fluxes sit in the list column `flux_compute`, with eight estimates each: four layer combinations times two diffusivity models, in micromoles per square metre per second. Rows where a sensor failed its checks hold `NA`, so read the quality columns (such as `soilCO2concentrationMeanQF`) first. The bundled June 2022 data for site SJER let you test without a token.

```r
library(neonSoilFlux)
# env <- acquire_neon_data(site_name = "SJER", download_date = "2022-06")   # needs token
# fluxes <- compute_neon_flux(env$site_data, env$site_megapit)
fluxes <- compute_neon_flux(input_site_env = sjer_env_data_2022_06,
                            input_site_megapit = sjer_megapit_data_2022_06)
long <- tidyr::unnest(fluxes[, c("startDateTime", "horizontalPosition", "flux_compute")],
                      flux_compute)
head(long[!is.na(long$flux), ])
```

Docs: https://github.com/jmzobitz/neonSoilFlux
