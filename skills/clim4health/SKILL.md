---
name: clim4health
description: clim4health, an R package that turns reanalysis, seasonal forecast and station data into area-level climate series for health models. Use when joining climate or seasonal forecasts to districts or case data in R.
license: CC0-1.0
metadata:
  package: cran:clim4health
  version: "0.1.2"
  checked: "2026-12-23"
  example: ran
---

Data move through the package as an `s2dv_cube` with dimensions dataset, var, sdate (start date), time, ensemble, latitude and longitude. The order is load, convert units, downscale, aggregate, then `c4h_convert()` to a data frame, `terra` or `sf` object.

`c4h_get()` downloads from the Copernicus Climate Data Store and needs your access token in `pat`, plus the dataset licences accepted on your profile page. Its `bbox` runs north, west, south, east. `c4h_downscale()` needs the CDO command-line tool installed and stops without it; loading, aggregating and verifying work without CDO. ERA5 temperatures load in kelvin. Average over `ensemble` last if you need forecast spread.

```r
# install.packages("clim4health")
library(clim4health)
p <- function(...) system.file("extdata", ..., package = "clim4health")
areas <- sf::read_sf(p("areas", "munip_vallecauca.gpkg"))
hcst <- c4h_load(p("hindcast"), variable = "t2m", year = 2010:2013,
                 month = 1, leadtime_month = 1:3, ext = "nc")
hcst <- c4h_convert_units(hcst, to = "celsius")
by_area <- c4h_space(hcst, areas, areas_id = "munip_code")
ens <- c4h_collapse(by_area, dim = "ensemble", fun = "mean")
df <- c4h_convert(ens, output_format = "data.frame", drop = TRUE)
```

Docs: https://bsc-es.github.io/GHRtools/docs/clim4health/clim4health
