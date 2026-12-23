---
name: copernicusclimatedatastore-jl
description: CopernicusClimateDataStore.jl, a Julia client that downloads ERA5 and ERA5-Land from the Climate Data Store. Use when Julia code needs reanalysis files by hour, month or year, or any other CDS dataset by request.
license: CC0-1.0
metadata:
  package: julia:CopernicusClimateDataStore
  version: "0.2.3"
  checked: "2026-12-23"
  example: read
---

You need a free CDS account, the ERA5 licence accepted on the dataset page, and `~/.cdsapirc` holding `url` and `key`.

The order of `area` depends on the function. `hourly` and `retrieve` take `[north, west, south, east]`. `monthly` and `yearly` take `[south, west, north, east]` and reorder it, although the README passes `yearly` a north-first box. For `hourly`, the named form `(lat=(35, 70), lon=(-15, 40))` avoids the question.

Give `hourly` several variables and it sends one request each; `batch=true` sends one request for all, which the docstring says is several times faster, and may return several files. Existing files are reused unless `overwrite=true`, except with `batch=true`, which always downloads again. `monthly` and `yearly` fetch every hour of the period, so they do not give monthly or yearly means. Set `dataset=:era5_land` for ERA5-Land. Values stay in ERA5 units: kelvin, metres of water, pascals.

```julia
# using Pkg; Pkg.add("CopernicusClimateDataStore")
using CopernicusClimateDataStore

files = hourly(variables = ["2m_temperature", "total_precipitation"],
               startyear = 2020, months = 6, days = 21, hours = 0:6:18,
               area = [70, -15, 35, 40],          # N, W, S, E
               batch = true, directory = "era5")

files = monthly(variables = "2m_temperature", year = 2020, month = 6,
                area = [35, -15, 70, 40],         # S, W, N, E
                directory = "era5")
```

Docs: https://numericalearth.github.io/CopernicusClimateDataStore.jl/dev/
