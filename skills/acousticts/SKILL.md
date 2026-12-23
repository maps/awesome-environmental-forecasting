---
name: acousticts
description: acousticTS, an R package of acoustic target-strength models. Use when predicting the echo of a fish, krill or calibration sphere across frequency or tilt with DWBA, KRM, modal-series or T-matrix models.
license: CC0-1.0
metadata:
  package: cran:acousticTS
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

Install with `install.packages("acousticTS")`; a source build needs a C++17 and a Fortran compiler. Build a shape, make it a scatterer, then run a model.

```r
library(acousticTS)
shape <- cylinder(length_body = 0.03, radius_body = 0.003)
krill <- fls_generate(shape = shape, g_body = 1.0357, h_body = 1.0279, theta_body = pi / 2)
krill <- target_strength(krill, frequency = c(38e3, 70e3, 120e3), model = "dwba")
extract(krill, "model")$DWBA   # frequency, ka, f_bs, sigma_bs, TS
available_models()
```

Lengths are metres, frequency is hertz, angles are radians and `TS` is in dB. `g` and `h` are density and sound-speed contrasts with the surrounding water. Assign the result: `target_strength()` returns the object with the model stored inside it.

Models replaced `DCM` with `TRCM` (`model = "trcm"`), which handles straight and bent cylinders. Load ready-made targets with `data(cod)`, `data(sardine)` or `data(krill)`. `simulate_ts()` repeats a model over varying parameters and runs in parallel by default. Version 2.1.0 rewrote the prolate spheroid solution (`"psms"`) and added C++ versions of `"krm"`, `"fcms"` and `"calibration"`, so recheck stored values from those models.

Docs: https://brandynlucca.github.io/acousticTS/
