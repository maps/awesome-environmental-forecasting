---
name: aigfs-aigefs-and-hgefs
description: NOAA's operational AI global forecasts, AIGFS (single), AIGEFS (31 members) and HGEFS (62-member hybrid). Use when you need a free 0.25 degree forecast to 16 days or its ensemble mean and spread.
license: CC0-1.0
metadata:
  package: url:https://nomads.ncep.noaa.gov/pub/data/nccf/com/aigfs/prod/
  version: "1.1"
  checked: "2026-12-23"
  example: ran
---

These replaced the experimental GraphCastGFS and EAGLE runs on 17 December 2025. The operational files are on NOMADS only. The AWS bucket `noaa-nws-graphcastgfs-pds` holds experimental versions. AIGFS v1.1 (27 July 2026) changed the training loss and fine-tuning, so score forecasts from before and after that date separately.

Files are 6-hourly GRIB2 on a 0.25 degree grid, in `pres` and `sfc` sets: AIGFS and AIGEFS run to 384 hours, HGEFS to 240. Surface files hold 2 m temperature, 10 m wind, sea-level pressure and precipitation. HGEFS publishes only statistics (`avg` and `spr`). AIGEFS also has members, under `memNNN/model/atmos/grib2/`. On 23 December 2026 NOMADS held two days of the ensembles, so archive what you need for verification.

```python
# pip install cfgrib xarray
import datetime as dt, urllib.request, xarray as xr

day = f"{dt.datetime.now(dt.timezone.utc) - dt.timedelta(days=1):%Y%m%d}"
root = "https://nomads.ncep.noaa.gov/pub/data/nccf/com"
url = f"{root}/hgefs/prod/hgefs.{day}/00/ensstat/products/atmos/grib2/hgefs.t00z.sfc.avg.f120.grib2"
# AIGFS: {root}/aigfs/prod/aigfs.{day}/00/model/atmos/grib2/aigfs.t00z.sfc.f120.grib2
urllib.request.urlretrieve(url, "hgefs.grib2")
t2m = xr.open_dataset("hgefs.grib2", engine="cfgrib", filter_by_keys={"shortName": "2t"})
```

Docs: https://www.weather.gov/media/notification/pdf_2025/scn25-89_AIGFS_AIGEFS_and_HGEFS.pdf
