---
name: gfed5nrt
description: GFED5NRT, daily global fire emissions and burned area for 2023 and 2024. Use when extending GFED5 past 2022 or comparing fire emissions by gas or ecosystem.
license: CC0-1.0
metadata:
  package: zenodo:18702700
  version: "5.1"
  checked: "2026-12-23"
  example: ran
---

All files sit in one 17 GB `tar.gz`. You can stream it and stop early:

```python
import io, tarfile, urllib.request
import xarray as xr

url = "https://zenodo.org/api/records/18702700/files/GFED5NRT.tar.gz/content"
with tarfile.open(fileobj=urllib.request.urlopen(url), mode="r|gz") as t:
    for m in t:
        if m.name.endswith(".nc"):
            ds = xr.open_dataset(io.BytesIO(t.extractfile(m).read()), engine="h5netcdf")
            break
```

Folders run `Daily` or `Monthly`, then `Species` or `Ecosystem`, then sensor and year. Use `CMB`, which combines both VIIRS satellites; `VNP` and `VJ1` hold one satellite each, so adding the three counts fires more than once.

The grid is 0.25 degrees. Ecosystem files hold `BA` in m2 per day and `EM` in g C per day for each cell and land type (`lct`). These are totals per cell, so sum them without area weighting.

Despite its name this release stops at 2024. It continues GFED5 (1997 to 2022), which used MODIS, so check for a step between 2022 and 2023.

Docs: https://doi.org/10.5281/zenodo.18702700
