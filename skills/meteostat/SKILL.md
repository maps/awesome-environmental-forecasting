---
name: meteostat
description: Meteostat, a Python client for historical weather station data and climate normals. Use when getting hourly, daily or monthly station observations for a place, or porting Meteostat 1.x code.
license: CC0-1.0
metadata:
  package: pypi:meteostat
  version: "2.4.0"
  checked: "2026-12-23"
  example: ran
---

Version 2 is a functional interface: `ms.daily()`, `ms.hourly()`, `ms.monthly()` and `ms.normals()` return a `TimeSeries`, and `.fetch()` gives a DataFrame or `None` when there is no data. It replaces the 1.x classes such as `Daily(...)`.

For a point, get stations with `ms.nearby()`, request their series, then call `ms.interpolate()`. Requests for more than 10 stations, 3 years of hourly data or 30 years of daily data raise an error until you set `ms.config.block_large_requests = False`; `ms.nearby()` returns up to 100 stations, so give it a `limit`. Gaps can be filled with model or reanalysis values; pass `model=False` for observations only, and `fetch(sources=True)` to see where each value came from. Normals default to 1991-2020 since 2.3.0. The daily mean column is `temp` (`tavg` in 1.x), snow depth is `snwd`, and wind is in km/h.

```python
# pip install meteostat
from datetime import date, datetime
import meteostat as ms

point = ms.Point(51.17, -4.11, 60)                 # lat, lon, elevation in m
stations = ms.nearby(point, limit=4)
daily = ms.daily(stations, date(2024, 1, 1), date(2024, 1, 31))
df = ms.interpolate(daily, point).fetch()
obs = ms.hourly("10637", datetime(2024, 1, 1), datetime(2024, 1, 2), model=False)
print(df.head(), obs.fetch(sources=True).head())
print(ms.normals("10637").fetch())
```

Docs: https://meteostat.net/docs/python
