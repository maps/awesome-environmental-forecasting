---
name: bgc-argo
description: BGC-Argo+, biogeochemical float data with a second round of quality control. Use when analysing ocean oxygen, nitrate, pH or dissolved inorganic carbon from Argo floats.
license: CC0-1.0
metadata:
  package: zenodo:22839721
  version: "1.0"
  checked: "2026-12-23"
  example: ran
---

The Zenodo record offers monthly 1 degree grids in NetCDF for nitrate (128 MB), oxygen (309 MB) and DIC (75 MB), a list of removed outliers (CSV), and every float profile in one 13 GB archive.

```python
import xarray as xr

# BGC_Argo_monthly_gridded_DIC_BGCArgoPlus_v1.0_2026_08.nc from Zenodo record 22839721
ds = xr.open_dataset("dic.nc").sortby("time")
dic = ds["DIC_BGCArgoPlus"].sel(z=10, lat=slice(-60, -40)).sel(time=slice("2020", "2020"))
print(dic.notnull().mean().compute())
```

Call `sortby("time")` first: the months in the DIC file are stored out of order, so date slices fail without it. Open files lazily, as 75 MB on disk expands to 13 GB. The grids are averages of the profiles that exist, with no interpolation, and most cells are empty. Variables carry no units in the file.

The team starts from Argo's ADJUSTED fields and removes outliers. Correcting the known bias in deep oxygen is listed as future work, so treat deep oxygen trends with care.

Docs: https://www.bgc-argo-plus.info/
