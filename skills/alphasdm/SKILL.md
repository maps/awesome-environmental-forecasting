---
name: alphasdm
description: AlphaSDM, an R package that fits species distribution models on AlphaEarth satellite embeddings in Earth Engine. Use when mapping habitat at 10 to 30 m from occurrence points without gathering environmental layers.
license: CC0-1.0
metadata:
  package: cran:AlphaSDM
  version: "0.2.0"
  checked: "2026-12-23"
  example: read
---

Reach for AlphaSDM when you have dated occurrence points and no predictor rasters: the 64 AlphaEarth bands are the predictors, and sampling, fitting and mapping all run in Earth Engine. It needs an Earth Engine project (free for noncommercial use) and a Python that `reticulate` can use. Records need a year from 2017 on, because each is matched to that year's embedding.

Model settings go in `params`, one list per model, with Earth Engine's argument names. `evaluate_models()` requires `predict_coords` with a `year` column and does no splitting of its own. Without a `present` column there, it returns predictions and no metrics. `generate_map()` writes one GeoTIFF per model plus the ensemble, by default in the working directory.

```r
install.packages("AlphaSDM")
library(AlphaSDM)
setup_gee(project = "your-project-id")   # opens a browser once
pres <- format_data(records, coords = c("lon", "lat"), year = "year")
occ  <- generate_pseudo_absences(pres, aoi = "bbox", strategy = "combined", n = nrow(pres))
test <- sample(nrow(occ), round(nrow(occ) / 5))
fit  <- evaluate_models(occ[-test, ], predict_coords = occ[test, ],
                        params = list(gbt = list(shrinkage = 0.01)))
fit$metrics$ensemble
maps <- generate_map(occ, aoi = "bbox", scale = 30, output_dir = "maps")
```

Docs: https://james-longo.github.io/AlphaSDM/
