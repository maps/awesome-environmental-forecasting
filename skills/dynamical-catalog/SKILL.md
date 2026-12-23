---
name: dynamical-catalog
description: dynamical-catalog, a Python package that opens dynamical.org forecast and analysis archives (GFS, GEFS, HRRR, IFS ENS, AIFS and more) as xarray. Use when you need a long forecast archive at a point or area without GRIB files.
license: CC0-1.0
metadata:
  package: pypi:dynamical-catalog
  version: "1.1.1"
  checked: "2026-12-23"
  example: ran
---

It needs Python 3.12 or newer and no login. `open()` takes a dataset id from `dynamical_catalog.list()`. Forecast datasets have `init_time` and `lead_time` dimensions, and valid time is their sum. The last `init_time` may still be filling, with NaN for missing lead times, so check it before use.

Pick the id by access pattern. Plain ids are chunked for a point or small area over many runs. Ids ending in `-virtual` are chunked for whole grids at one time and hold every model variable, with levels under `group="pressure_level"` or `"model_level"`. Pass `chunks=None` and select before loading, since the archives reach terabytes. Units follow the dataset (GFS `temperature_2m` is in °C). HRRR and HRDPS use projected `x` and `y`. Model analyses join the earliest lead times of successive runs, so they are not observations.

```python
# pip install dynamical-catalog
import dynamical_catalog

ds = dynamical_catalog.open("noaa-gfs-forecast", chunks=None)
t2m = ds["temperature_2m"].sel(latitude=51.0, longitude=-4.0, method="nearest")
run = t2m.isel(init_time=-3).sel(lead_time=slice("0h", "48h")).load()
print(run.attrs["units"], run.init_time.values)
levels = dynamical_catalog.open("noaa-hrrr-forecast-48-hour-virtual",
                                group="pressure_level", chunks=None)
```

The current dataset list and conventions are at https://dynamical.org/llms.txt.

Docs: https://dynamical.org/catalog/
