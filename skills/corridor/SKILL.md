---
name: corridor
description: corridoR, an R package that models gene flow along migration corridors and its shift under climate change. Use when relating pairwise FST or migration direction to landscape rasters between sampled sites.
license: CC0-1.0
metadata:
  package: cran:corridoR
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("corridoR")`. Beyond a least-cost distance, it summarises raw environmental layers inside a weighted corridor and models net direction as well as differentiation.

```r
library(corridoR)
ex <- corridor_example(acc = TRUE)          # simulated range with 80 sites
pc <- read_genotypes(ex$files$structure)    # also GENEPOP, VCF, GenAlEx, FSTAT, PLINK
fst <- pairwise_fst(pc)
dM <- directional_gst(pc)$dM                # antisymmetric: sign gives direction
corridor_extract(ex$env, data.frame(from = "M20", to = "M60"), acc = ex$acc, q = 0.05)
```

`q` sets the corridor width. `select_bandwidth()` picks one for each feature group, and `rank_resistance()` compares candidate resistance surfaces. Then `fit_connectivity()` fits a Cubist model, `predict()` applies it to future layers, and `map_pairwise()` with `plot_shift()` draws the change.

Discard cross-validated R2 values from 0.1.0: they were inflated, because A to B and B to A could land in different folds. Convert PLINK `.bed` files with `plink --recode A` first. The package masks `least_cost_paths()` from windscape, so prefix the call if both are loaded.

Docs: https://paulmaier.github.io/corridoR/
