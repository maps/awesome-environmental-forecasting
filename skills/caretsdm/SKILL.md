---
name: caretsdm
description: caretSDM, an R package for species distribution models with caret. Use when fitting SDMs on a grid or river network with caretSDM, or when old scripts pass crs, expect ensembles from predict_sdm, or used MaxEnt.
license: CC0-1.0
metadata:
  package: cran:caretSDM
  version: "1.9.7"
  checked: "2026-12-23"
  example: ran
---

Changes since the versions a model is likely to know: `predict_sdm()` no longer builds ensembles, so follow it with `ensemble_sdm()` (since 1.7); the `crs` argument is now `occ_crs` in `occurrences_sdm()` and `output_crs` in `sdm_area()` (since 1.9.2, the old name still works with a warning).

Refit MaxEnt models from versions before 1.9.3, which trained on background points as if they were presences. `algo = "maxent"` needs a `background()` step first.

`th` in `predict_sdm()` keeps models whose mean ROC is above it; the default is 0.9, and the call stops if no model passes. Many algorithms need their own package (for example naivebayes). When it is missing, `train_sdm()` prints a message, leaves that algorithm out and fits the others, so check which models came back.

```r
install.packages("caretSDM")
library(caretSDM)
set.seed(1)                           # small demo data: some seeds leave no model above th
sa <- sdm_area(parana, cell_size = 100000, output_crs = 6933) |>
  add_predictors(bioc) |> select_predictors(c("bio1", "bio12")) |> add_scenarios()
i <- occurrences_sdm(occ, occ_crs = 6933) |> input_sdm(sa) |>
  pseudoabsences(method = "random", n_set = 2) |> background(proportion = 1)
ctrl <- caret::trainControl(method = "cv", number = 3, classProbs = TRUE, returnResamp = "all",
                            summaryFunction = summary_sdm, savePredictions = "all")
i <- train_sdm(i, algo = "maxent", ctrl = ctrl)
i <- predict_sdm(i, th = 0.5) |> ensemble_sdm()
```

Docs: https://luizesser.github.io/caretSDM/
