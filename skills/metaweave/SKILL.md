---
name: metaweave
description: metaweave, an R package that builds local species interaction networks from range maps. Use when predicting who interacts with whom in each grid cell from distributions plus a regional interaction model.
license: CC0-1.0
metadata:
  package: cran:metaweave
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Reach for metaweave when you have presence rasters for two groups (plants and pollinators, prey and predators) and pairwise interaction probabilities, and want a network and its metrics in every cell. It does not fit distributions; bring those from an SDM or range maps. Any value other than 0 or `NA` counts as present, so threshold suitability maps first.

Give `probability_matrix_model()` a matrix of species-pair probabilities with species names on both sides, or `block_model()` a guild table and guild probabilities. Raster layer names must match the matrix names. Species missing from the matrix are left out of the network and listed in its `metadata`.

The list names passed to `run_spatial_inference()` must equal `row_group` and `column_group`. Cells with fewer than `min_species` in either group are skipped. Metrics are in `out$result$index` and as rasters in `out$spatial$data`. The maximum-entropy model, `maxent_model()`, is marked experimental.

```r
install.packages("metaweave")
library(metaweave)
layers <- function(n) { r <- terra::rast(nrows = 10, ncols = 10, nlyrs = length(n), names = n)
  terra::setValues(r, rbinom(100 * length(n), 1, 0.6)) }
plants <- layers(c("p1", "p2", "p3")); animals <- layers(c("a1", "a2"))
P <- matrix(runif(6), 3, dimnames = list(names(plants), names(animals)))
model <- probability_matrix_model(P, row_group = "plants", column_group = "animals")
out <- run_spatial_inference(list(plants = plants, animals = animals), model, min_species = 2)
out$spatial$data
```

Docs: https://cran.r-project.org/package=metaweave
