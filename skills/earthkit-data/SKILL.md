---
name: earthkit-data
description: earthkit-data, ECMWF's Python reader for GRIB, NetCDF and other weather data from files, URLs, the CDS and MARS. Use when converting GRIB to xarray, or when code written before version 1.0 fails or selects nothing.
license: CC0-1.0
metadata:
  package: pypi:earthkit-data
  version: "1.4.0"
  checked: "2026-12-23"
  example: ran
---

Since 1.0, `from_source()` returns a data object. Convert it with `.to_fieldlist()` or `.to_xarray()`; `available_types` lists the choices.

Field keys are now grouped: use `parameter.variable`, `time.valid_datetime`, `vertical.level` and `ensemble.member`. GRIB keys need a prefix, as in `metadata.shortName`. The old `sel(shortName="t")` raises no error and returns zero fields, so check the length.

In xarray, the ensemble dimension is `member`, and its labels are strings: select `member="1"`. Choose time dimensions with `time_dims`, for example `["valid_time"]`; the default is reference time and step. Dimensions of length one are dropped unless you pass `squeeze=False`. Write with `to_target()`, which replaced `save()`, and join with `concat()`, because `+` now adds the values.

```python
# pip install earthkit-data
import earthkit.data as ekd

data = ekd.from_source("sample", "ens_cf_pf.grib")   # or "file", "my.grib"
fl = data.to_fieldlist()
print(fl.ls())
t1 = fl.sel({"parameter.variable": "t", "ensemble.member": "1"})
ds = data.to_xarray(time_dims=["valid_time"])
print(ds.sel(member="1").t.shape)                    # (2, 19, 36)
t1.to_target("file", "member1.grib")
```

Docs: https://earthkit-data.readthedocs.io/en/latest/release-notes/migration_1.0.0.html
