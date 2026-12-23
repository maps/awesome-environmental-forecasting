---
name: xnc-drought
description: xnc-drought, Python code for SPI, SPEI, soil-moisture and streamflow drought indices, PET and return levels on large xarray grids. Use when computing standardised drought indices over a gridded record.
license: CC0-1.0
metadata:
  package: github:artessen/xnc-drought
  version: "1.1.0"
  checked: "2026-12-23"
  example: ran
---

`agg_period` counts time steps of `periodicity`. A 3-month SPI is `[3]` on monthly data and `[9]` on dekadal data. The result is a tuple with one Dataset per period, so unpack it.

`spei` takes precipitation minus PET as its input; compute PET with `xnc_drought.pet` and report which method you used. Values outside the fitted range come back as infinity, which breaks means and plots, so set `bound_extremes=3` and say that you did. Since 1.1.0, `pzero_method="centre_of_mass"` gives dry months a finite value instead. A cell needs at least 20 values per calendar month in the reference period (`min_obs_points`), or it stays missing. SPI counts only non-zero totals, so months that are often dry drop out.

Put the code under a `__main__` guard: with `ncores` above 1 the workers import your script again. For large grids, set `max_memory_gb`. An SPI of -2 says nothing about a return period; use `xnc_drought.extremes.return_levels` for that.

```python
# pip install "git+https://github.com/artessen/xnc-drought.git"
import numpy as np, pandas as pd, xarray as xr
import xnc_drought as xd

if __name__ == "__main__":
    time = pd.date_range("1991-01-01", "2024-12-01", freq="MS")
    pr = xr.DataArray(np.random.default_rng(0).gamma(2, 40, (time.size, 3, 3)),
        coords={"time": time, "lat": [50., 51, 52], "lon": [0., 1, 2]},
        dims=("time", "lat", "lon"), name="pr")
    spi3, spi12 = xd.spi(pr, var_name="pr", periodicity="monthly",
        agg_period=[3, 12], reference_period=[1991, 2020], bound_extremes=3)
    print(spi3["spi"].sel(time="2024-08-01"))
```

Docs: https://github.com/artessen/xnc-drought
