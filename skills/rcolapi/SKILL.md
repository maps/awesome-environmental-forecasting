---
name: rcolapi
description: rcolapi, an R client for the Catalogue of Life and ChecklistBank. Use when checking species names, synonyms, classification or distribution in R, or replacing deprecated rgbif name functions.
license: CC0-1.0
metadata:
  package: cran:rcolapi
  version: "0.0.2"
  checked: "2026-12-23"
  example: read
---

It is a community package whose authors call it experimental. It grew out of the Catalogue of Life's own `rcol`, which is not on CRAN, and keeps that package's `col_*()` and `clb_*()` function names.

`col_*()` functions use the latest extended Catalogue of Life release and hold it fixed for the session. `col_key()` shows which one, so record it with your results. `clb_*()` functions take `dataset =`, for example `"COL25"` for the 2025 annual release. Ids such as `"4CGXP"` are text and match the default keys in `rgbif` 3.9 and `pygbif` 0.7.

In `col_match_checklist()` results, `match` is `FALSE` for a name that was not found and `NA` for a failed request, with the reason in `error`. When the matching service is down, calls retry with waits of up to a minute each, so a run can look frozen. Lookups by id use a different service and can still work.

```r
install.packages("rcolapi")
library(rcolapi)
col_key()                                    # release in use
m <- col_match_checklist(c("Panthera leo", "Schinus molle"))
m[is.na(m$match), c("verbatim_name", "error")]   # failed requests
col_classification("4CGXP", wide = TRUE)     # by id
col_synonyms("4CGXP")
```

Docs: https://paulesantos.github.io/rcolapi/
