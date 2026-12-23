---
name: occurrencecleaner
description: OccurrenceCleaner, an R package that flags doubtful species occurrence records at any scale. Use when cleaning millions of GBIF records, or when CoordinateCleaner is too slow or runs out of memory.
license: CC0-1.0
metadata:
  package: cran:OccurrenceCleaner
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

OccurrenceCleaner runs CoordinateCleaner's tests in C++ and can stream files from disk, with extra tests on GBIF issue, basis and establishment columns. Flags mean the opposite of CoordinateCleaner's: `TRUE` in `flag_*` marks a record that fails.

`flag_occurrences()` runs every test the columns allow, and `test_plan()` lists what was skipped and why. Choose the tests to filter on in `keep_unflagged()`. With `tests` left out it drops a record that fails any test, including `capital` and `urban`, which removes many good city records.

Counts differ from CoordinateCleaner by default, because the institution list is larger and the land layer finer. Set `reference = "CoordinateCleaner"` to use that package's tables. For large tables pass a file path and an output directory in `out`; use `tally_flags()` to compare rules.

```r
install.packages("OccurrenceCleaner")
library(OccurrenceCleaner)
x <- data.frame(species = c("a", "a", "b", "c"),
                decimalLongitude = c(12.55, 0, 16.37, 2.35),
                decimalLatitude  = c(55.69, 0, 48.21, 48.85))
f <- flag_occurrences(x)
clean <- keep_unflagged(f, tests = c("invalid", "zero", "sea", "institution"))   # drops only 0, 0
tally_flags(f, by = "species", rules = list(strict = c("zero", "capital"), mild = "zero"))
```

Docs: https://gillescolling.com/OccurrenceCleaner/
