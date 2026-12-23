---
name: rlandfire
description: rlandfire, R client for the LANDFIRE Product Service. Use when ordering LANDFIRE fuel, canopy or vegetation rasters for an area, or when an older script fails on layer names or landfireAPI().
license: CC0-1.0
metadata:
  package: cran:rlandfire
  version: "2.0.2"
  checked: "2026-12-23"
  example: ran
---

LANDFIRE changed its layer names on 18 March 2026, and rlandfire 2.0.2 follows them. Names now look like `LF2022_CC` or `LF2016_EVT`; `viewProducts()` opens the current table. Call `landfireAPIv2()`, which replaced `landfireAPI()` in 2.0.0 and requires an email address (no account).

```r
# install.packages("rlandfire")
library(rlandfire)
area <- sf::st_as_sf(sf::st_sfc(sf::st_buffer(sf::st_point(c(-105.4, 40.15)), 0.05), crs = 4326))
aoi <- getAOI(area)
req <- landfireAPIv2(products = c("LF2016_CC", "LF2022_CC"), aoi = aoi,
                     email = "you@example.org", execute = FALSE)   # builds the request only
req$request$url
# drop execute = FALSE to submit, then: r <- landfireVSI(req)      # SpatRaster
```

Use the person's own email. `getAOI()` takes `extend` in map units of the input. Output defaults to a local Albers projection at 30 m; set `projection` (a WKID) and `resolution` to change it. The download is one zipped multiband GeoTIFF whose band names end in the region, such as `LF2022_CC_CONUS`. `background = TRUE` returns at once; poll with `checkStatus()`.

Docs: https://github.com/bcknr/rlandfire
