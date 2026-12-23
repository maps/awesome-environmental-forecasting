---
name: national-water-model
description: National Water Model, NOAA streamflow analyses and forecasts for US rivers. Use when fetching forecast flow for a river reach or coastal water levels from public buckets.
license: CC0-1.0
metadata:
  package: url:https://water.noaa.gov/about/nwm
  version: "3.1"
  checked: "2026-12-23"
  example: ran
---

```python
import io
import xarray as xr
from obstore.store import S3Store

store = S3Store("noaa-nwm-pds", region="us-east-1", skip_signature=True)
key = "nwm.20261222/short_range/nwm.t00z.short_range.channel_rt.f001.conus.nc"
ds = xr.open_dataset(io.BytesIO(bytes(store.get(key).bytes())), engine="h5netcdf")
flow = ds.streamflow.sel(feature_id=101)
```

Change the date in the key; the bucket goes back to January 2025. Files are named by cycle (`t00z`) and lead hour (`f001`), one file of about 14 MB per hour. `streamflow` is in m3/s. `feature_id` is the NHDPlus v2 ComID within the lower 48 states. Files hold no coordinates, so join to the NWM hydrofabric for locations.

Version 3.1 has run since 18 August 2026; check `NWM_version_number` in each file. Medium-range coastal forecasts now reach 5 days, down from 10. Forecasts now absorb gauge readings available at run time, so their first hours follow observations: leave those hours out when scoring skill, and do not pool scores from 3.0 and 3.1. Folders ending `_no_da` hold runs without gauge data.

Docs: https://water.noaa.gov/about/nwm
