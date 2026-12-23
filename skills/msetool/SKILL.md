---
name: msetool
description: MSEtool, an R package for fisheries management strategy evaluation. Use when building an operating model, writing or testing a management procedure, or running older openMSE code on version 4.
license: CC0-1.0
metadata:
  package: cran:MSEtool
  version: "4.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 4 adds a second engine. Build operating models with `OM()`, `Stock()`, `Fleet()`, `Obs()` and `Imp()`, for any number of stocks, fleets, areas and seasons. Install with `install.packages("MSEtool")`.

```r
library(MSEtool)
ConstTAC <- function(data, ...) Advice(TAC = 1000)
class(ConstTAC) <- "mp"
om <- SingleStockOM   # bundled example
nSim(om) <- 4
mse <- runMSE(om, MPs = c("CurrentEffort", "ConstTAC"), silent = TRUE)
SBiomass(mse)   # tibble: Sim, Stock, Year, Period, Value, Variable, Units, MP
Landings(mse)
```

A management procedure for the new engine takes a `data` object, returns `Advice()` and has class `"mp"` in lower case. If the class is missing, `runMSE()` only warns and returns the historical simulation, so check that the result has class `mse`.

`new("OM", ...)` creates a legacy object, and `runMSE()` sends it to the old engine with `MP` class procedures. `Convert()` turns it into the new class. `SS2OM()` and other old importers still work but will be removed; use `ImportSS()`, `ImportBAM()` or `ImportWHAM()`.

Docs: https://msetool.openmse.com/
