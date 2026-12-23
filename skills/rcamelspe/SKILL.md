---
name: rcamelspe
description: rcamelspe, an R package for CAMELS-PE, daily weather, streamflow and catchment attributes for 136 basins in Peru. Use when doing large-sample hydrology or regionalisation with Peruvian catchments.
license: CC0-1.0
metadata:
  package: cran:rcamelspe
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("rcamelspe")`. It ships a sample of two catchments, and every loader reads that sample until you download the full set (120 MB from Zenodo, no login).

```r
library(rcamelspe)
# download_pe_data(dest_dir = "CAMELS-PE")      # full data; also sets the path
stations <- load_pe_metadata(type = "stations")
attrs <- load_pe_attributes(c("topographic", "landcover"))
q <- load_pe_timeseries(gauge_ids = "PE_110139", variables = c("prec", "flow_obs"),
                        start_date = "2000-01-01", end_date = "2000-06-30")
```

Check `nrow(stations)`: 2 means you are still on the sample and 136 is the full set. The sample covers only the year 2000 and its `flow_obs` is all NA, so the example shows no observed flow until you download. The download unpacks one folder down: in a new session run `set_camels_pe_path("CAMELS-PE/CAMELS-PE")`.

Flow is in mm/day. `flow_obs` is the observed record and has many gaps, while `flow_sim` is a model simulation. The hydrological signatures in the attributes come from the simulated flow, so compute your own from `flow_obs` for work on observations. Dates run from 1981 to 2025. The data licence is CC BY 4.0. `RCamelsPE` is a separate package with similar function names.

Docs: https://github.com/PaulESantos/rcamelspe
