---
name: camels-kr
description: CAMELS-KR, catchment attributes, weather and streamflow for 282 South Korean catchments. Use when training or testing rainfall-runoff models on Korean rivers.
license: CC0-1.0
metadata:
  package: zenodo:25275935
  version: "1.2.1"
  checked: "2026-12-23"
  example: ran
---

Download `CAMELS-KR.zip` (362 MB) from Zenodo record 25275935 and read it without unpacking:

```python
import zipfile
import pandas as pd

z = zipfile.ZipFile("CAMELS-KR.zip")
gid = 1001620
loc = pd.read_csv(z.open("CAMELS-KR/CAMELS_KR_location_attributes.csv"), index_col="gauge_id")
obs = pd.read_csv(z.open("CAMELS-KR/Hydrological time series/"
                         f"CAMELS_KR_Hydrological_timeseries_{gid}.csv"), parse_dates=["date"])
obs.columns = obs.columns.str.strip()
```

The last column name ends with a space, which `strip()` removes. Folder names contain spaces too.

Series are daily from 1981 to 2025. `discharge_vol` is observed flow in m3/s and `discharge_spec` in mm/day; both have long gaps. The separate `Simulated hydrological time series` folder holds LSTM and HBV output. Keep it out of any score against observations, and test on 2016 to 2025, since those models were trained on 1981 to 2015.

Catchments nest: use `upstream_basin_ids` and `is_headwater` to stop related basins falling on both sides of a split. Version 1.2.1 corrected gauge coordinates, so replace earlier copies.

Docs: https://doi.org/10.5281/zenodo.21256681
