---
name: pyghcnh
description: pyghcnh, a small Python client that loads NOAA GHCN-hourly station weather into pandas and computes degree days. Use when you need sub-daily station temperature, wind or rain in Python, or a replacement for ISD readers.
license: CC0-1.0
metadata:
  package: pypi:pyghcnh
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

It needs Python 3.12 or newer. Import the class from its module, `from pyghcnh.GHCNh import GHCNh`; the README's `from pyghcnh import GHCNh` gives you the module in 0.2.0 and calling it fails. Pass a path for the station list, because the default writes it inside `site-packages`.

`get_data()` returns raw reports on a UTC index, several an hour at many airports, so resample before treating rows as hours. A year that cannot be read is printed and skipped, so check the returned years. Units are °C, m/s, % and mm. `get_period_of_record()` can download 500 MB or more. `to_daily()` splits days in the time zone you give it, drops wind direction, and adds `hdd` and `cdd`.

```python
# pip install pyghcnh
from pyghcnh.GHCNh import GHCNh
from pyghcnh.resampling import to_daily

g = GHCNh("ghcnh-station-list.csv")             # downloaded here if absent
print(g.closest_weather_stations(lat=51.17, lon=-4.11, n=3))
df = g.get_data("UKI0000EGLL", start_year=2024, end_year=2024)
hourly = df["temperature"].resample("1h").mean()
daily = to_daily(df, tz="Europe/London", hdd_threshold=15.5)
```

Docs: https://github.com/jmarrec/pyghcnh
