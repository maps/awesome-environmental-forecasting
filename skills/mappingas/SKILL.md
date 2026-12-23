---
name: mappingas
description: mappingAS, an R package that screens species against IUCN Criterion B from occurrence points. Use when estimating EOO, AOO, locations and habitat loss for a preliminary Red List category.
license: CC0-1.0
metadata:
  package: cran:mappingAS
  version: "1.13.2"
  checked: "2026-12-23"
  example: ran
---

`assess_species()` does the whole screening: EOO, AOO on 2 km cells, subpopulations, locations, land-cover conversion and, on request, fire and protected areas. The result is preliminary and needs an assessor.

Set `initiative = "auto"` outside Brazil to pick the MapBiomas product for each species' country. The default, `"brazil"`, reads MapBiomas Brazil. Either way, a species without MapBiomas data gets the global Sentinel-2 land cover, so check the `mapbiomas_initiative` column. On 23 December 2026 the MapBiomas Brazil file refused anonymous access and Brazilian species fell back to Sentinel-2 too, with a warning. No account is needed; `mapbiomas = FALSE` works offline.

In 1.13.2 a small range stays NT in `category_B` until you pass `decline = TRUE` or other sub-criteria yourself; converted land is reported and does not count as decline. `provisional_cat` uses the size thresholds alone.

Check species with few or clustered points by hand on CRAN 1.13.2. It does not raise EOO to AOO when EOO is smaller, as IUCN asks, so clustered points can get an EOO near 0 and a CR flag for B1. GitHub release 1.15.0 fixes this, writes codes in the official form and infers decline from a habitat trend, so categories can differ between the two. In 1.13.2 AOO uses random grid shifts; call `set.seed()` first.

```r
install.packages("mappingAS")         # 1.15.0: remotes::install_github("lucasbarreirageo/mappingAS")
library(mappingAS)
occ <- read_occurrences(system.file("extdata", "example_occurrences.csv", package = "mappingAS"))
set.seed(1)
res <- assess_species(occ, mapbiomas = FALSE)
res$summary[, c("species", "eoo_km2", "aoo_km2", "provisional_cat", "category_B")]
```

Docs: https://lucasbarreirageo.github.io/mappingAS/
