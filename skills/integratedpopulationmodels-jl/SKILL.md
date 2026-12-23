---
name: integratedpopulationmodels-jl
description: IntegratedPopulationModels.jl, joint models of territory occupancy and capture-recapture data in Julia. Use when you estimate survival from marked animals plus territory surveys, or want a worked population model.
license: CC0-1.0
metadata:
  package: julia:IntegratedPopulationModels
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

`territory_survival` fits marked-bird histories and territory occupancy together, so cheap occupancy surveys sharpen the survival estimates. It implements the model of Badia-Boher and others (2026) and runs on PracticalBayes.jl.

Histories are an individuals by years matrix of codes: 1 ringed as a nestling, 2 seen at one year, 3 seen breeding, 4 recovered dead, 5 not seen. Those codes assume first breeding at two years; for another age pass `lifecycle=LifeCycle(first_breeding_age=3)`, which adds a code per extra year and moves the later ones up. Occupancy is territories by years, with `missing` for years without a survey. `integrated=false` fits capture-recapture alone, and `precision_gain(fit, cmr)` compares the two. Defaults are 4 chains of 1000 warmup and 1000 draws; start Julia with several threads to run chains in parallel. The code is MIT; the peregrine data are CC BY 4.0 and the hoopoe data GPL-3.0-or-later.

```julia
using IntegratedPopulationModels
data = peregrines()
fit = territory_survival(data.histories, data.occupancy; data.territory, data.years,
                         sites=data.territories, site_years=data.territory_years,
                         survival=@formula(S ~ eagle_owl + arable_z),
                         draws=1000, warmup=1000, chains=4)
predict_survival(fit, (eagle_owl=[0, 1], arable_z=[0, 0]))
annual_survival(fit)
```

Install with `Pkg.add("IntegratedPopulationModels")`.

Docs: https://EvoArt.github.io/IntegratedPopulationModels.jl/dev/
