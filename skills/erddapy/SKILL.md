---
name: erddapy
description: erddapy, a Python client that builds ERDDAP requests and opens the result in pandas or xarray. Use when pulling buoy, glider, satellite or model data from any ERDDAP server in Python.
license: CC0-1.0
metadata:
  package: pypi:erddapy
  version: "3.3.3"
  checked: "2026-12-23"
  example: ran
---

`xarray` and a netCDF reader are not installed with it; add them for `to_xarray()`. Use `protocol="tabledap"` with `to_pandas()` for stations and gliders, and `protocol="griddap"` for grids. For grids, call `griddap_initialize()` after setting `dataset_id`: it fills `constraints` and `variables` from the server, with time set to the latest step only and space set to the whole globe. Narrow both before you download.

Since 3.1 xarray can open an ERDDAP URL directly with `engine="erddapy"`. In 3.0 the optional arguments of `urlopen` became keyword-only, and `to_pandas()` takes pandas options as keywords, with HTTP options in `requests_kwargs`.

```python
# pip install erddapy xarray netCDF4
from erddapy import ERDDAP
import xarray as xr
e = ERDDAP(server="https://coastwatch.pfeg.noaa.gov/erddap", protocol="griddap")
e.dataset_id = "jplMURSST41"
e.griddap_initialize()
e.constraints.update({"time>=": "2024-07-01T09:00:00Z", "time<=": "2024-07-02T09:00:00Z",
                      "latitude>=": 36.5, "latitude<=": 36.7,
                      "longitude>=": -122.2, "longitude<=": -122.0})
e.variables = ["analysed_sst"]
ds = e.to_xarray()
same = xr.open_dataset(e.get_download_url(response="nc"), engine="erddapy")
```

Docs: https://ioos.github.io/erddapy
