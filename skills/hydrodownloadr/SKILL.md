---
name: hydrodownloadr
description: hydrodownloadR, an R package from the Global Runoff Data Centre for daily river data from 38 national services. Use when listing gauges or downloading discharge, level or water temperature in R.
license: CC0-1.0
metadata:
  package: cran:hydrodownloadR
  version: "0.1.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("hydrodownloadR")`.

```r
library(hydrodownloadR)
hydro_services()[, c("provider_id", "country", "license")]
x <- hydro_service("UK_NRFA")
timeseries_parameters(x)
st <- stations(x)
q <- timeseries(x, parameter = "water_discharge", stations = "39001",
                start_date = "2020-01-01", end_date = "2020-01-10", mode = "range")
```

Pass `mode = "range"` whenever you give dates. Almost every adapter defaults to `mode = "complete"`, which ignores them and asks for the whole record. Pass `stations`, because the default is every station of the provider.

The result has one row per value with `unit`, `quality_code` and `source_url`. Adapters break when an agency changes its service: `SE_SMHI` returned HTTP 406 for discharge on 23 December 2026, while its station list worked. Norway needs `NVE_API_KEY` and Brazil needs `ANA_IDENTIFICADOR` and `ANA_SENHA` as environment variables. Reuse terms differ by provider and are listed in `hydro_services()`.

Docs: https://hydrodownloadr.bafg.de/
