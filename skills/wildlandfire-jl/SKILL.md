---
name: wildlandfire-jl
description: WildlandFire.jl, fire behaviour equations in Julia (Rothermel spread, NFDRS, FSim, level-set) on ModelingToolkit. Use when computing fire spread rate or danger indices, or coupling a fire model to other equations.
license: CC0-1.0
metadata:
  package: julia:WildlandFire
  version: "0.1.3"
  checked: "2026-12-23"
  example: ran
---

Each model is a ModelingToolkit system, so you build it, simplify it with `mtkcompile`, set parameters and solve. Reach for it when you want gradients or coupling to an atmosphere model; `RothermelFireSpread` alone gives a rate of spread at a point, and `LevelSetFireSpread` moves a fire front.

Everything is in SI units, unlike the published equations and most fuel tables. Convert: surface-area-to-volume ratio 1/ft times 3.281 to 1/m, load lb/ft² times 4.882 to kg/m², wind ft/min times 0.00508 to m/s. `U` is midflame wind, and slope is `tanϕ`.

```julia
# using Pkg; Pkg.add(["WildlandFire", "ModelingToolkit", "NonlinearSolve"])
using WildlandFire, ModelingToolkit, NonlinearSolve
sys = mtkcompile(RothermelFireSpread())
p = Dict(sys.σ => 11483.0, sys.w0 => 0.166, sys.δ => 0.3048,   # short grass, fuel model 1
         sys.Mx => 0.12, sys.Mf => 0.05, sys.tanϕ => 0.0, sys.U => 1.0)
sol = solve(NonlinearProblem(sys, p))
sol[sys.R]                                                     # rate of spread, m/s
```

The first solve compiles for several minutes. NFDRS and FSim components are separate systems (`BurningIndex`, `FireOccurrenceLogistic` and others). Use 0.1.3: earlier versions gave NaN at cells with no fuel.

Docs: https://github.com/EarthSciML/WildlandFire.jl/blob/main/docs/src/rothermel.md
