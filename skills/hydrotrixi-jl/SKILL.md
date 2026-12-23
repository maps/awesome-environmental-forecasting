---
name: hydrotrixi-jl
description: HydroTrixi.jl, high-order adaptive solvers for the one-dimensional Richards equation in Julia. Use when simulating infiltration in unsaturated soil and mass conservation or adaptive meshes matter.
license: CC0-1.0
metadata:
  package: julia:HydroTrixi
  version: "0.1.4"
  checked: "2026-12-23"
  example: ran
---

Add it from the General registry together with Trixi, on Julia 1.10 or newer. The README describes only a clone, but the registered package works.

```julia
using Pkg; Pkg.add(["HydroTrixi", "Trixi"])
using HydroTrixi, Trixi
problem = HydrologicProblemCeliaHaverkamp(tspan = (0.0, 360.0))
mesh = TreeMesh(problem.domain..., initial_refinement_level = 5, periodicity = false)
semi = SemidiscretizationImplicit(mesh, problem, DGSEM(polydeg = 3);
    solver_parabolic = ParabolicFormulationLocalDG(),
    passive_variables = PassiveVariablesBoundaryFlux1D(), form = MixedForm())
ode = semidiscretize(semi, problem.tspan; jacobian = SparseJacobian())
result = solve_implicit(ode; dt = 1e-2, adaptive = true, reltol = 1e-7, abstol = 1e-11,
    error_control_block = evolved_variable_block, isoutofdomain = pressure_head_out_of_domain)
d = solution_data_1d(result)     # d.time, d.x, d.values
```

Call `solve_implicit()`, which sets up the implicit time stepping, in place of the usual `solve()`. `MixedForm()` evolves water content and pressure head together and conserves mass; `PressureHeadForm()` is the alternative.

Soil models are `VanGenuchten` and `Haverkamp`. Ready problems include `HydrologicProblemCeliaNewMexico`. It covers one dimension only. The bundled example scripts also need `SciMLBase` installed.

Docs: https://tjbmontoya.com/HydroTrixi.jl/stable
