---
name: mhw-mad
description: MHW-MAD, daily global marine heatwave and cold spell maps under several definitions. Use when testing how baseline, threshold or duration choices change heatwave statistics.
license: CC0-1.0
metadata:
  package: zenodo:21835325
  version: "1.0"
  checked: "2026-12-23"
  example: ran
---

Zenodo holds only a README and `manifest.csv`, which lists every dataset id. The data sit on two open Danish Meteorological Institute servers: ERDDAP for subsets and https://download.dmi.dk/public/MHW/ for whole files.

```python
import urllib.request
import xarray as xr

base = "https://erddap.dmi.dk/erddap/griddap/mhw_raw_wmoClim_90p_5d_cat.nc"
box = ("cat_HW%5B(2024-08-01):1:(2024-08-05)%5D"
       "%5B(35.0):1:(45.0)%5D%5B(0.0):1:(20.0)%5D")
urllib.request.urlretrieve(f"{base}?{box}", "mhw.nc")
category = xr.open_dataset("mhw.nc").cat_HW.round()
```

Round the categories before use. ERDDAP returns 0.99998 for category 1, so `astype(int)` turns it into 0. Values run from 0 (none) to 4 (extreme); cold spells are in `cat_CS` as positive numbers.

Ids read detrending, baseline, percentile, minimum days, then `cat`, `anom` or `clim`. Only some combinations exist, so check the manifest. The grid is 0.05 degrees, daily from 1982 to 2024. Each day is a separate chunk, which makes long series at one point slow; request small boxes.

Docs: https://doi.org/10.5281/zenodo.21835325
