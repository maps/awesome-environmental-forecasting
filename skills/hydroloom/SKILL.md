---
name: hydroloom
description: hydroloom, a USGS R package for river network topology. Use when ordering a network, adding stream order or level paths, accumulating downstream, indexing gauges to flowlines, or replacing nhdplusTools.
license: CC0-1.0
metadata:
  package: cran:hydroloom
  version: "1.3.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("hydroloom")`. It works on any network table with `id` and `toid` columns, where an outlet has `toid` 0, and it now holds the network functions that were in nhdplusTools.

```r
library(hydroloom)
x <- data.frame(id = 1:5, toid = c(3, 3, 5, 5, 0), length_km = c(4, 3, 5, 2, 6),
                area_sqkm = c(10, 8, 6, 4, 9), name = c("a", "", "a", "", "a"))
net <- sort_network(hy(x)) |> add_streamorder()
net$total_km2 <- accumulate_downstream(net, "area_sqkm")
net <- add_levelpaths(net, name_attribute = "name", weight_attribute = "total_km2")
navigate_hydro_network(net, start = 5, mode = "UM")
```

Since 1.2.0 tables carry classes and functions check them: `navigate_hydro_network()` stops until `add_levelpaths()` has run. `group_by()`, `summarise()` and `as_tibble()` drop the class, so wrap the result in `hy()` again; `filter()`, `mutate()`, `select()` and joins keep it. Mode `"UT"` also needs a `dn_topo_sort` column, which NHDPlus tables have.

Use `to_flownetwork()` for braided networks; `add_toids(return_dendritic = FALSE)` is deprecated. 1.3.0 adds `get_confluences()` and `get_subpath()` for distances along a main stem. The repository documents 1.4.0, which is not yet on CRAN.

Docs: https://doi-usgs.github.io/hydroloom/
