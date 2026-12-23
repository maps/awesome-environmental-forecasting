---
name: herbie
description: Herbie, a Python package that finds NOAA, ECMWF and other forecast GRIB2 files in cloud archives and reads chosen fields into xarray. Use when pulling past or current HRRR, GFS, RRFS, IFS or AIFS fields.
license: CC0-1.0
metadata:
  package: pypi:herbie-data
  version: "2026.11.0"
  checked: "2026-12-23"
  example: ran
---

The package installs as `herbie-data` and imports as `herbie`. Since 2026.10.0, `model="ifs"` returns the 0.1° grid for dates from 20 October 2026 (the 00 UTC run that day has no 0.1° file, so it is not found), and those files are split: the default is the surface file, and pressure levels need `levtype="pl"`. Pass `resolution="0p25"` for the older grid with every field in one file. A series that crosses that date changes grid unless you set the resolution.

`fxx` is the lead time in hours. The search string is a regular expression matched against the file's index, so look at `H.inventory()` first: NOAA files use names such as `TMP:2 m above ground` and ECMWF files use `:2t:`. Only the matching bytes are downloaded. NOAA's RRFS and REFS, which replaced NAM and HREF in November 2026, are `model="rrfs"` and `model="refs"`.

```python
# pip install herbie-data
from herbie import Herbie

H = Herbie("2026-12-21", model="ifs", product="oper", fxx=24)       # 0.1 degree, surface
t2m = H.xarray(":2t:")
P = Herbie("2026-12-21", model="ifs", product="oper", fxx=24, levtype="pl")
Q = Herbie("2026-12-21", model="ifs", product="oper", fxx=24, resolution="0p25")
R = Herbie("2026-12-21 06:00", model="hrrr", product="sfc", fxx=6)
hrrr = R.xarray("TMP:2 m above ground")                             # kelvin
```

Docs: https://herbie.readthedocs.io/
