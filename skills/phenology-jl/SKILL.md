---
name: phenology-jl
description: Phenology.jl, a Julia package that predicts budbreak and bloom dates from temperature. Use when fitting degree-day or chilling-and-forcing models to observed dates, or combining several into an ensemble.
license: CC0-1.0
metadata:
  package: github:cropbox/Phenology.jl
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

The package is not in Julia's General registry, so add it by URL. It needs Julia 1.13 or newer, and the first install precompiles for several minutes.

Weather is a table with `date` (or `time`) and `temperature` in °C, one row per day through the last day of the season. A season is named by its ending year: 2020 starts on 1 October 2019, and `dos` counts days from there. Settings go in a `config` tuple, and later entries override earlier ones, so pass `(base, fitted)`. Check the `reached` column before using a date: when it is false, `date` is only where the clock stopped. If `LinearAlgebra` is also loaded, write `Phenology.normalize`.

```julia
using Pkg; Pkg.add(url="https://github.com/cropbox/Phenology.jl"); Pkg.add(["Cropbox", "DataFrames"])
using Cropbox, DataFrames, Dates, Phenology
temp(d) = 12 - 11cospi(2 * (dayofyear(d) - 15) / 365) + 1.5sin(0.8 * (year(d) - 2010))
dates = Date(2009, 10, 1):Day(1):Date(2021, 5, 31)
weather = DataFrame(date = dates, temperature = temp.(dates))
base = (; weather, Tb = 5)
truth = estimate(GD, 2010:2021; config = (; weather, Tb = 4, Rd = 130), target = :date)
obs = DataFrame(year = 2010:2021, date = truth.date)
fitted = calibrate(GD, 2010:2016, obs; config = base, parameters = (Rd = (40, 180),),
                   optim = (MaxSteps = 100, TraceMode = :silent))
estimate(GD, 2017:2021; config = (base, fitted), target = [:date, :dos, :reached])
```

Docs: https://cropbox.github.io/Phenology.jl/stable/
