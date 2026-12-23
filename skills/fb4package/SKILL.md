---
name: fb4package
description: fb4package, Fish Bioenergetics 4.0 as an R package. Use when estimating how much a fish ate from its growth, or simulating growth from ration, temperature and diet in a script instead of the FB4 Shiny app.
license: CC0-1.0
metadata:
  package: cran:fb4package
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("fb4package")`. Species parameters come from the bundled `fish4_parameters`, by scientific name and life stage.

```r
library(fb4package)
data(fish4_parameters)
sp <- fish4_parameters[["Oncorhynchus tshawytscha"]]
bio <- Bioenergetic(species_params = sp$life_stages$adult, species_info = sp$species_info,
  environmental_data = list(temperature = data.frame(Day = 1:100, Temperature = 12)),
  diet_data = list(proportions = data.frame(Day = 1:100, Alewife = 0.7, Shrimp = 0.3),
    prey_names = c("Alewife", "Shrimp"), energies = data.frame(Day = 1:100, Alewife = 4900, Shrimp = 3200)),
  simulation_settings = list(initial_weight = 1800, duration = 100))
bio$species_params$predator$ED_ini <- 4200
bio$species_params$predator$ED_end <- 5000
res <- run_fb4(bio, strategy = "binary_search", fit_to = "Weight", fit_value = 3000)
res$summary$p_value; head(res$daily_output)
```

Weights are grams, energies J/g and temperatures degrees C. Some species, chinook included, have no predator energy density and stop until you supply it. In 2.1.0 a single `ED_data` value gives `NA` results; use `ED_ini` with `ED_end`, or a vector of `duration + 1` values.

For standard errors use `strategy = "mle"` or `"bootstrap"` with `observed_weights`.

Docs: https://hansttito.github.io/fb4package/
