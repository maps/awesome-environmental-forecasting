---
name: lightson
description: lightson, an R package that downloads night-time lights from NASA Black Marble and ISRO Bhuvan and averages them by region. Use when tracking light emissions, electrification or outages by district or country.
license: CC0-1.0
metadata:
  package: cran:lightson
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Choose the source first. `ntl_download()` gives calibrated NASA radiance for anywhere since 2012, yearly, monthly or daily, and needs a free Earthdata token in `EARTHDATA_TOKEN`. NASA also asks you to accept the MERIS and Sentinel licences in your Earthdata profile. `bhuvan_stats()` and `bhuvan_raster()` cover India without a login.

Values are nW/cm²/sr. Bhuvan rasters hold only four classes turned into representative numbers, so bright cities read too low; use them for maps and NASA data for measurement. `bhuvan_stats()` returns the portal's own state figures, which can be far above the raster mean (Delhi 2021: 1,513 against 158), so keep the two apart. Bhuvan data from 2024 on come from a different collection than 2012 to 2023, so a step between those years may be processing. Daily NASA data drop poor-quality pixels by default (`quality = "high"`).

```r
install.packages("lightson")
library(lightson)
states <- bhuvan_stats(years = 2020:2021)      # no login; state, year, mean_radiance
head(states)

# NASA Black Marble, needs EARTHDATA_TOKEN
# lights <- ntl_download("IND", years = 2020:2023, token = earthdata_token())
# panel  <- extract_panel(lights, get_india_admin("state"), id_col = "state_name")
```

Docs: https://github.com/saketlab/lightson
