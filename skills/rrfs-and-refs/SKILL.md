---
name: rrfs-and-refs
description: RRFS and REFS, NOAA's hourly 3 km North American forecast and its ensemble. Use when you need US convection-scale forecasts, or when a script requests NAM, HREF, SREF or HiResW.
license: CC0-1.0
metadata:
  package: url:https://nomads.ncep.noaa.gov/pub/data/nccf/com/rrfs/prod/
  version: "1.0"
  checked: "2026-12-23"
  example: ran
---

RRFS and REFS became operational on 3 November 2026 and replaced NAM, SREF, HREF and HiResW (the Guam HiResW domain stays). HRRR still runs and supplies two REFS members for the contiguous US and Alaska.

RRFS starts every hour. The 00, 06, 12 and 18 UTC cycles run to 84 h and the others to 18 h. REFS ensemble products and the five RRFS ensemble members run to 60 h, on those four cycles only. Files are split into `prslev` (pressure levels) and `2dfld` (surface and 2D fields), for domains `conus`, `ak`, `hi`, `pr` and a 13 km `na` grid. RRFS lead times have three digits (`f012`) and REFS two (`f12`). NOMADS holds about two days; the AWS bucket `noaa-rrfs-ops-pds` goes back to August 2026.

```python
# pip install herbie-data
from herbie import Herbie

# rrfs.YYYYMMDD/CC/rrfs.tCCz.2dfld.3km.fFFF.conus.grib2
H = Herbie("2026-12-22 06:00", model="rrfs", product="2dfld", domain="conus", fxx=12)
t2m = H.xarray(":TMP:2 m above ground")
# refs.YYYYMMDD/CC/ensprod/refs.tCCz.prob.fFF.conus.grib2
# products: mean sprd pmmn lpmm avrg prob eas ffri
E = Herbie("2026-12-22 06:00", model="refs", product="prob", domain="conus", fxx=12)
print(E.inventory()["search_this"].head())
```

Docs: https://www.weather.gov/media/notification/pdf_2026/scn26-048_Updated_RRFS_and_REFS_Implementation.aaf.pdf
