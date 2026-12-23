---
name: rattains
description: rATTAINS, an R client for EPA's ATTAINS records of assessed, impaired and restored waters. Use when you need Clean Water Act listings, causes of impairment or pollution plans (TMDLs) for US waters.
license: CC0-1.0
metadata:
  package: cran:rATTAINS
  version: "1.2.0"
  checked: "2026-12-23"
  example: read
---

EPA has required an API key since May 2026, so use 1.2.0 or newer. Keys are free from api.data.gov/signup. Put `RATTAINS_TOKEN="yourkey"` in `.Renviron` and restart R.

All arguments are case-sensitive text, including the year, `reporting_cycle = "2020"`. The function for a 12-digit watershed is `huc12_summary()`. Records sit under `items`. Since 1.1.0 automatic unnesting is less reliable, and the author advises `.unnest = FALSE` followed by your own `tidyr::unnest()`. `tidy = FALSE` returns the raw JSON. `domain_values()` with no argument lists the allowed codes. When the service cannot be reached, the functions print a message and return `NULL`.

```r
install.packages("rATTAINS")
library(rATTAINS)
tx <- state_summary(organization_id = "TCEQMAIN", reporting_cycle = "2020", .unnest = FALSE)
tx$items

huc <- huc12_summary(huc = "020700100204", .unnest = FALSE)
tidyr::unnest(huc, items) |>
  tidyr::unnest(summaryByParameterImpairments, names_repair = "minimal")
```

Docs: https://mps9506.github.io/rATTAINS/
