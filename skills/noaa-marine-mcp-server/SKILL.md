---
name: noaa-marine-mcp-server
description: noaa-marine-mcp-server, an MCP server for NOAA tide stations and data buoys. Use when an agent needs US tide or current predictions, observed water levels, storm surge, or the latest buoy reading.
license: CC0-1.0
metadata:
  package: npm:@cyanheads/noaa-marine-mcp-server
  version: "0.7.3"
  checked: "2026-12-23"
  example: ran
---

Needs Node 24 or newer, or Bun, and no key. It gives observations and tide predictions. It has no wave or weather forecasts and no buoy history beyond the newest 24 rows.

Start with `noaa_marine_find_stations`, by coordinates and `types`. Its `query` matches station names, so a town with no station of that name returns nothing. Tide stations often have no gauge, so look for `water_level` in `capabilities` before asking for observations.

For recent water levels use `interval: "6min"`. `hourly` is published about a month late and fails with `verified_data_lag`. Tide station times are local and buoy times are UTC, so pass `time_zone: "gmt"` when you compare them. A reply shows 50 rows, about five hours of 6-minute data, unless you raise `limit` (up to 1,000). Tide heights default to feet; `units: "metric"` gives metres. Buoy waves, wind and temperatures are always metric. Heights are above mean lower low water unless you set `datum`.

```sh
claude mcp add noaa-marine -- npx -y @cyanheads/noaa-marine-mcp-server@latest
# then call:
# noaa_marine_find_stations        {"latitude": 37.8, "longitude": -122.46, "radius_km": 30, "types": ["water_level"]}
# noaa_marine_get_tide_predictions {"station_id": "9414290", "begin_date": "2026-12-23", "end_date": "2026-12-24", "units": "metric"}
# noaa_marine_get_conditions       {"station_id": "46026"}
```

The project ships a fuller skill: https://github.com/cyanheads/noaa-marine-mcp-server/blob/main/skills/noaa-marine-guide/SKILL.md

Docs: https://github.com/cyanheads/noaa-marine-mcp-server
