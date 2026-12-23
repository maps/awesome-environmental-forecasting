---
name: practicalecobayes-jl
description: PracticalEcoBayes.jl, Gibbs kernels for ecological models in Julia. Use when you fit occupancy, N-mixture, autologistic or Potts models with discrete latent states that NUTS cannot sample.
license: CC0-1.0
metadata:
  package: julia:PracticalEcoBayes
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

Each kernel draws one block of a model from its exact full conditional, inside the `Gibbs` sampler of PracticalBayes.jl. That package has its own `@model` and `Gibbs`, so load it instead of Turing. Kernels: `PolyaGammaLogit` for logistic coefficients, `OccupancyStates`, `NMixtureAbundance`, `IsingStates` and `PottsLabels`.

Each kernel takes a function of the current state `c`, returning the pieces its conditional needs; read other variables from `c.values`. `PolyaGammaLogit` uses its own `prior_mean=0` and `prior_sd=2.5`, so pass both when the prior in your model differs. Leave missing visits out with `ismissing`, and restrict the detection regression to sites whose current state is occupied. `sample` returns a FlexiChain.

```julia
using PracticalBayes, PracticalEcoBayes, Distributions
using LogExpFunctions: logistic
@model function occupancy(y)                      # y: sites x visits
    β ~ Normal(0, 2.5); α ~ Normal(0, 2.5)
    z = Vector{Bool}(undef, size(y, 1))
    for i in axes(y, 1)
        z[i] ~ Bernoulli(logistic(β))
        for j in axes(y, 2); y[i, j] ~ Bernoulli(z[i] * logistic(α)); end
    end
end
y = Int.(rand(40) .< 0.6) .* Int.(rand(40, 3) .< 0.7)
spl = Gibbs(
    :z => OccupancyStates(c -> (fill(logistic(c.values.β), size(y, 1)),
                                fill(logistic(c.values.α), size(y)...), y), :z),
    :β => PolyaGammaLogit(c -> (ones(size(y, 1), 1), c.values.z), :β),
    :α => PolyaGammaLogit(c -> (v = findall(i -> c.values.z[i[1]], CartesianIndices(y));
                                (ones(length(v), 1), y[v])), :α))
chn = sample(occupancy(y), spl, 2000; progress=false)
```

Install with `Pkg.add(["PracticalBayes", "PracticalEcoBayes"])`.

Docs: https://EvoArt.github.io/PracticalEcoBayes.jl/dev/
