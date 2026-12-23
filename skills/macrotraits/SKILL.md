---
name: macrotraits
description: MacroTraits, traits of 1,893 marine seabed species worldwide. Use when linking benthic samples to body size, feeding, mobility or burrowing traits in R.
license: CC0-1.0
metadata:
  package: zenodo:24318255
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

The data come inside an R package, `fuzR`, which is on Zenodo and not on CRAN. Download `fuzR_0.1.0.tar.gz` from record 24318255.

```r
install.packages("fuzR_0.1.0.tar.gz", repos = NULL, type = "source")
library(fuzR)
data(MacroTraits)
unique(MacroTraits$labels[c("Trait.ID", "Trait")])
w <- fuz.tab(which.traits = c(4, 25, 40))
w$tab["Abra alba", ]
```

`MacroTraits` is a list of tables: `taxonomy`, `traits`, `labels`, `distributions`, `provinces` and `references`. `traits` is long, with one row per species, trait and category.

`Score` is a fuzzy weight with no common scale: most are 0 or 1, and some reach 62. Divide by the total for that species and trait to get shares before comparing species. `fuz.tab()` renumbers the traits you select from 1, so read their names from `w$lab` and not from the original ids.

The package needs `raster` installed. Match species names against WoRMS first, because joins are by name. Each row has a `Reference.ID` to cite.

Docs: https://doi.org/10.5281/zenodo.20555887
