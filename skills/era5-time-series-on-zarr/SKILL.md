---
name: era5-time-series-on-zarr
description: ERA5 Zarr stores in the Copernicus Climate Data Store (beta), read directly with xarray. Use when you need decades of ERA5 at a point or small area, or short global maps, without queued cdsapi requests.
license: CC0-1.0
metadata:
  package: url:https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-timeseries
  version: "none"
  checked: "2026-12-23"
  example: read
---

Each store comes twice. `geoChunked` suits long series at a few cells, and `timeChunked` suits whole maps for a few steps. Single-level data are hourly. Pressure-level data are 6-hourly (00, 06, 12, 18 UTC) on 13 levels from 1000 to 50 hPa, although the dataset title says hourly.

Only some variables are included: 18 surface fields such as `t2m`, `d2m`, `tp`, `u10` and `ssrd`, three wave fields at 0.5°, and `z q r t u v w` on levels. Dimensions are `time`, `pressureLevel`, `latitude` (south to north) and `longitude` (-180 to 179.75). Units are ERA5's own: K, and metres for `tp`. Recent months are preliminary. A free account key is required, sent as a bearer token. ECMWF calls the service beta, so keep a `cdsapi` fallback.

```python
# pip install xarray zarr fsspec aiohttp dask
import os, xarray as xr

base = "https://arco.datastores.ecmwf.int"
sfc = f"{base}/cadl-arco-geo-002/arco/reanalysis_era5_single_levels/sfc/geoChunked.zarr"
pl = f"{base}/cadl-arco-geo-048/arco/reanalysis_era5_pressure_levels/pl/geoChunked.zarr"
auth = {"headers": {"Authorization": f"Bearer {os.environ['CDSAPI_KEY']}"}}
ds = xr.open_zarr(sfc, consolidated=True, storage_options=auth)
t2m = ds["t2m"].sel(latitude=51.0, longitude=-4.0, method="nearest").load()
t850 = xr.open_zarr(pl, consolidated=True, storage_options=auth)["t"].sel(pressureLevel=850)
```

Docs: https://cds.climate.copernicus.eu/datasets/reanalysis-era5-pressure-levels-timeseries
