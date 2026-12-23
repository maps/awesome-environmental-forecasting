---
name: hydrocan
description: hydrocan, an R package for provincial and utility river gauges in Canada. Use when reading flow or level from Quebec, Hydro-Quebec, British Columbia or Hakai stations that tidyhydat does not cover.
license: CC0-1.0
metadata:
  package: cran:hydrocan
  version: "0.0.3"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("hydrocan")`. It covers four sources: `cehq` (Quebec), `hydroquebec`, `bc_aquarius` (British Columbia) and `hakai_erddap`. For the federal Water Survey of Canada network use `tidyhydat`.

```r
library(hydrocan)
hc_list_sources()                        # what each source offers, with its licence
st <- hc_read_stations("cehq")
q <- hc_read_daily_flows(c("030101", "3-230"), start_date = Sys.Date() - 30)
```

The source is worked out from the station id; pass `source =` to fix it. `hc_read_flows()` gives sub-daily flow, and `hc_read_levels()` and `hc_read_daily_levels()` give stage. Flow is in m3/s and level in m, as the `unit` column says. Daily readers return a `date` column, and sub-daily readers a `timestamp` in UTC. Check `parameter`, because Hydro-Quebec also reports `water_inflow`.

Hydro-Quebec serves only about the last 10 days, under a non-commercial licence (CC BY-NC 4.0). CEHQ has daily data only. British Columbia logger sites can lag by months, so a recent request may return no rows. `hc_citation()` gives the reference to cite.

Docs: https://github.com/HakaiInstitute/hydrocan
