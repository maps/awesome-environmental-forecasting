---
name: turing-jl
description: Turing.jl, probabilistic programming in Julia. Use when you write or sample a Turing model, or port code that expects MCMCChains output, SGLD, per-variable MH proposals or NamedDist.
license: CC0-1.0
metadata:
  package: julia:Turing
  version: "0.49.1"
  checked: "2026-12-23"
  example: ran
---

Since 0.45 `sample` returns a FlexiChain. Index it with `chn[@varname(ρ)]` or a symbol, and summarise with `Turing.summarystats(chn)`. For the old type, run `using MCMCChains` and pass `chain_type=MCMCChains.Chains`; Turing no longer loads that package.

`MH()` proposes from the prior and `MH(cov_matrix)` is a random walk over all linked parameters. To tune one variable, give it its own `MH(cov_matrix)` block inside `Gibbs`. `SGLD` and `SGHMC` were removed in 0.48. Gibbs models must create missing values as variables inside the model, since a `missing` in the arguments is refused, and every variable needs a block. For SMC the log evidence is `chain[:log_normalizing_constant]`, called `:logevidence` before 0.47; the value from `PG` is biased, so do not compare models with it.

```julia
using Turing
@model function ar1(y)
    a ~ Normal(0, 1)
    ρ ~ Uniform(-1, 1)
    σ ~ Exponential(1)
    for t in 2:length(y)
        y[t] ~ Normal(a + ρ * y[t-1], σ)
    end
end
y = cumsum(randn(60)) .* 0.3
chn = sample(ar1(y), NUTS(), MCMCThreads(), 1000, 4)
Turing.summarystats(chn)
```

Install with `Pkg.add("Turing")`.

Docs: https://turinglang.org/docs/
