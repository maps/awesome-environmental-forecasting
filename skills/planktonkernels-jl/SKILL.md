---
name: planktonkernels-jl
description: PlanktonKernels.jl, shared grids, fields and tracer kernels for plankton ecosystem models in Julia. Use when building a plankton model on CPU or GPU, or working on PlanktonIndividuals.jl internals.
license: CC0-1.0
metadata:
  package: julia:PlanktonKernels
  version: "0.1.5"
  checked: "2026-12-23"
  example: ran
---

This is the common backend of PlanktonIndividuals.jl and PlanktonContinuum.jl. Reach for one of those when you want a complete model, and use this package to write your own. It needs Julia 1.11 or later and is in the General registry.

```julia
using PlanktonKernels
arch = CPU()
grid = RectilinearGrid(size = (8, 8, 4), x = (0, 100), y = (0, 100), z = (0, -20),
                       topology = (Periodic, Periodic, Bounded))
initial = bgc_tracer_default_init()      # e.g. initial.NO3 == (init = 0.8, rand_noise = 0.1)
tracers = generate_bgc_tracers(arch, grid, initial, Float32)
no3 = interior(tracers.NO3, grid)        # 8 x 8 x 4, without halos
```

The README calls `bgc_tracer_init()` and reads `initial.initial_condition`; neither exists in 0.1.5, so use the names above. To change a starting value, `merge` a new `(init = ..., rand_noise = ...)` into `initial`, and keep all 15 tracers. Depth runs downward, so `z` ends at a negative number.

Transport comes from `tracer_advection!`, `tracer_diffusion!` and `tracer_sinking!`. The package first appeared in September 2026, so pin the version.

Docs: https://github.com/JuliaOcean/PlanktonKernels.jl
