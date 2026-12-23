---
name: phylospatial
description: phylospatial, an R package that maps phylogenetic diversity and endemism. Use when testing whether diversity or endemism is high or low against a null model, or when rechecking ps_rand results from before 1.7.0.
license: CC0-1.0
metadata:
  package: cran:phylospatial
  version: "1.7.0"
  checked: "2026-12-23"
  example: ran
---

Rerun `ps_rand()` tests made with 1.2.0 to 1.6.0 and the default null model, `fun = "tip_shuffle"`: those versions compared the data with unshuffled copies of itself and returned quantiles of 0 at every site. In all versions before 1.7.0, ties counted against the observed value, so sites that a null model cannot alter looked significantly low. Ties now count as one half, which can also change CANAPE categories.

`wt_row` and `wt_col` now raise an error. For a null model restricted to nearby sites, pass `site_groups`, for example from `ps_tile_groups()`, with `fun = "nullcat"` or `"quantize"`. `summary` accepts several values, and `"ties"` shows where the null model gave no comparison.

Occurrence probabilities are used as they are; there is no need to threshold SDM output. Two faults remain in 1.7.0 and are fixed on GitHub: `MPDT` and `VPDT` are wrong for trees reordered with `ape::ladderize()`, and a custom `clade_fun` is ignored unless `data_type = "other"`.

```r
install.packages("phylospatial")
library(phylospatial)
comm <- terra::rast(system.file("extdata", "moss_comm.tif", package = "phylospatial"))
tree <- ape::read.tree(system.file("extdata", "moss_tree.nex", package = "phylospatial"))
ps   <- phylospatial(comm, tree)
div  <- ps_diversity(ps, metric = c("PD", "PE"))
rand <- ps_rand(ps, metric = c("PD", "PE"), n_rand = 20, summary = c("quantile", "ties"))
```

Docs: https://matthewkling.github.io/phylospatial/
