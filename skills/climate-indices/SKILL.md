---
name: climate-indices
description: climate_indices, a Python library for SPI, SPEI, PDSI, EDDI, fire-weather and flood-potential indices. Use when computing drought or fire indices from NumPy or xarray data, or porting scripts that ran the `spi` command.
license: CC0-1.0
metadata:
  package: pypi:climate-indices
  version: "3.4.0"
  checked: "2026-12-23"
  example: ran
---

Import from the package root and pass an `xarray.DataArray`: the start year, periodicity and calibration period come from its `time` coordinate. Monthly series must start in January and daily series on January 1. NumPy input needs `periodicity`, `data_start_year`, `calibration_year_initial` and `calibration_year_final` in every call, and a time-first grid also needs `spatial_time_major=True` when its shape is ambiguous.

From 3.0 the command line is `climate_indices --index spi`; the separate `spi` command is gone. `Distribution` lives in `climate_indices.vocabulary`. Percentage of normal is a ratio, so 1.0 is normal. `edi` measures effective precipitation and `eddi` measures evaporative demand. Refit saved Pearson parameters under 3.4.0, because its fits changed. The project calls `scpdsi()` experimental, with undetermined licence terms.

```python
# pip install climate-indices
import numpy as np, pandas as pd, xarray as xr
from climate_indices import spi, spei
from climate_indices.vocabulary import Distribution

time = pd.date_range("1990-01-01", periods=360, freq="MS")
rng = np.random.default_rng(42)
da = lambda x: xr.DataArray(x, coords={"time": time}, dims="time", attrs={"units": "mm"})
precip, pet = da(rng.gamma(2, 40, 360)), da(rng.gamma(9, 8, 360))
spi3 = spi(precip, scale=3, distribution=Distribution.gamma)
spei3 = spei(precip, pet, scale=3, distribution=Distribution.loglogistic)
```

Docs: https://climate-indices.readthedocs.io/en/latest/
