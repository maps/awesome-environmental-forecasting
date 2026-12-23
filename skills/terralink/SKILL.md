---
name: terralink
description: terralink, an R package that places habitat corridors under an area budget. Use when choosing which patches to link, comparing corridor scenarios, or scripting the TerraLink QGIS plugin.
license: CC0-1.0
metadata:
  package: cran:terralink
  version: "1.8.2"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("terralink")`. The GitHub repository still holds 1.7.0, and its README uses old strategy names.

```r
library(terralink)
res <- terralink_vector(
  patches = terralink_sample_data("vector"),
  strategy = "most_connected_networks", units = "metric",
  budget = 2.5, min_patch_size = 0.1,               # hectares
  min_corridor_width = 20, max_search_distance = 500  # metres
)
res$corridors           # sf polygons
res$metrics$pc_pre; res$metrics$pc_post
res$strategy_stats      # shows the strategy that ran
```

Use `"most_connected_networks"`, `"most_connected_networks_2"`, `"largest_single_network"` or `"landscape_fluidity"`. Any other name runs the default without a warning, including `"reachable_habitat_advanced"` from the README, so check `strategy_stats` (the default reports itself as `most_connected_habitat`).

Vector patches need a CRS but any will do: `terralink_vector()` works in the local UTM zone and returns results in the input CRS. Rasters are not reprojected, so give `terralink_raster()` a projected one in metres. It defaults to `units = "pixels"`, where the budget is a number of corridor cells. Routing around barriers (`obstacle_layers`) needs gdistance. Compare scenarios on the same data and workflow, since raster and vector runs give different numbers.

Docs: https://cran.r-project.org/package=terralink
