---
name: noaa-coops
description: noaa-coops, NOAA tide gauge, current and coastal weather station data in pandas. Use when fetching US water levels, tide predictions, datums, sea level trends or high-tide flooding counts.
license: CC0-1.0
metadata:
  package: pypi:noaa-coops
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Find station IDs in a box, then ask one station for a product. Always pass `units` and `time_zone`.

```python
from noaa_coops import Station, get_stations_from_bbox

ids = get_stations_from_bbox(lat_coords=[40.4, 40.9], lon_coords=[-74.2, -73.7])
battery = Station(id="8518750")
levels = battery.get_data(begin_date="20260601", end_date="20260603", product="water_level",
                          datum="MLLW", units="metric", time_zone="gmt")
highs = battery.get_data(begin_date="20260601", end_date="20260603", product="daily_max_min",
                         max_min_type="max", datum="MLLW", units="metric", time_zone="gmt")
```

Water levels come back as `v` (value), `s` (standard deviation), `f` (flags) and `q` (quality). Long requests are split into blocks, so look at `df.attrs["missing_blocks"]` for gaps that failed to download. Datums are in `battery.datums`.

Version 1.0.0 (September 2026) needs Python 3.11 and is the first PyPI release since 0.4.0. Its `get_derived_product()` returns `"sea_level_trends"`, `"slr_projections"`, `"htf_annual"` flood-day counts and more. Check `stationId` in the trends result against your station: NOAA's service sometimes answers with every station, and the package keeps the first one, which is Nawiliwili in Hawaii.

Docs: https://github.com/GClunies/noaa_coops
