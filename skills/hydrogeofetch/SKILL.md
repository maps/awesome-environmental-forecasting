---
name: hydrogeofetch
description: hydrogeofetch, the USGS R package for NHDPlus and 3DHP river network data, successor to nhdplusTools. Use when fetching US flowlines, catchments or basins, or updating nhdplusTools code.
license: CC0-1.0
metadata:
  package: cran:hydrogeofetch
  version: "2.0.5"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("hydrogeofetch")`. It replaces nhdplusTools, which stays on CRAN until October 2028. Functions that carried over keep their names and arguments.

```r
library(hydrogeofetch); library(hydroloom); library(sf)
pt <- st_sfc(st_point(c(-89.362239, 43.090266)), crs = 4326)
comid <- discover_nhdplus_id(pt)
up <- navigate_nldi(list(featureSource = "comid", featureID = comid),
                    mode = "UT", distance_km = 20)
fl <- get_nhdplus(comid = as.integer(up$UT_flowlines$nhdplus_comid),
                  realization = "flowline")
net <- add_toids(hy(fl))
navigate_hydro_network(net, start = comid, mode = "UM")
```

2.0.0 moved network analysis to `hydroloom`. Use `navigate_hydro_network()` for `get_UT()`, `get_UM()`, `get_DM()` and `get_DD()`, `index_points_to_lines()` for `get_flowline_index()`, `add_streamorder()` for `get_streamorder()`, `add_levelpaths()` for `get_levelpaths()`, and `accumulate_downstream()` for `calculate_total_drainage_area()`.

Web responses are cached in memory for the session. `hydrogeofetch_cache_settings(mode = "filesystem")` keeps them on disk. `get_3dhp()` reads the newer 3D Hydrography Program data.

Docs: https://doi-usgs.github.io/hydrogeofetch/
