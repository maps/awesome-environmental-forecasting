---
name: numericalearth-jl
description: NumericalEarth.jl, coupled ocean, sea-ice, land and atmosphere simulation in Julia. Use when running realistic or idealised ocean models on Oceananigans, or replacing ClimaOcean.jl.
license: CC0-1.0
metadata:
  package: julia:NumericalEarth
  version: "0.10.0"
  checked: "2026-12-23"
  example: ran
---

This package succeeds ClimaOcean.jl. It needs Julia 1.10 or later. The example cools and stirs a 100 m water column for six hours.

```julia
using NumericalEarth, Oceananigans, Oceananigans.Units
grid = RectilinearGrid(size = 20, z = (-100, 0), topology = (Flat, Flat, Bounded))
ocean = ocean_simulation(grid; coriolis = FPlane(latitude = 50))
set!(ocean.model, T = z -> 15 + 0.05z, S = 35)
surface = RectilinearGrid(size = (), topology = (Flat, Flat, Flat))
atmosphere = PrescribedAtmosphere(surface, range(0, 1days, length = 3))
parent(atmosphere.temperature) .= 283.15       # K
parent(atmosphere.specific_humidity) .= 0.006
parent(atmosphere.velocities.u) .= 10          # m/s
model = OceanOnlyModel(ocean; atmosphere)
run!(Simulation(model, Δt = 5minutes, stop_time = 6hours))
```

Temperature and humidity are fields of the atmosphere itself in 0.10. This run warns that `radiation` is missing; pass `radiation = JRA55PrescribedRadiation(arch)` with `JRA55PrescribedAtmosphere(arch)` for realistic forcing.

Pin the version, since breaking releases arrive about monthly. Version 0.10 moved solver options into a `solver` object and cannot restore older checkpoints. Since 0.9 `ocean_simulation` refuses a three-dimensional grid with Oceananigans' default halo of 3: pass `halo = (6, 6, 4)`, or `(7, 7, 5)` for an immersed grid. Single columns like this one are exempt.

ECCO downloads read `ECCO_USERNAME` and `ECCO_WEBDAV_PASSWORD` from the environment.

Docs: https://numericalearth.github.io/NumericalEarthDocumentation/stable/
