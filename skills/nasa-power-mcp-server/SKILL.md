---
name: nasa-power-mcp-server
description: nasa-power-mcp-server, an MCP server for NASA POWER solar, wind, temperature and rainfall history. Use when an agent needs daily or typical-month weather at a point for solar sizing, crops or buildings.
license: CC0-1.0
metadata:
  package: npm:@cyanheads/nasa-power-mcp-server
  version: "0.5.1"
  checked: "2026-12-23"
  example: ran
---

Needs Node 24 or newer, or Bun, and no key. POWER is gridded history: weather cells are about 0.5 by 0.625 degrees and solar cells 1 degree, so nearby sites can return the same numbers.

Choose variables through `selection`, which needs a `mode`: `{"mode": "parameters", "parameters": [...]}`, or `"mode": "preset"` for a named set. Find codes with `nasa_power_search_parameters`.

`PRECTOTCORR` is mm per day in daily and monthly data, so multiply monthly values by the days in the month; hourly data is mm per hour. Daily and monthly solar units follow `community`: `RE` gives kWh/m²/day and `AG` gives MJ/m²/day. Monthly requests take `startYear` and `endYear` in place of dates. The newest days come back null until NASA releases them. Monthly results include an extra annual row; drop it before averaging. Large results are stored as tables you read with `nasa_power_dataframe_query`.

```sh
claude mcp add nasa-power -- npx -y @cyanheads/nasa-power-mcp-server@latest
# then call nasa_power_get_timeseries with:
# {"latitude": 40.0, "longitude": -105.0, "temporalResolution": "daily",
#  "startDate": "2025-06-01", "endDate": "2025-06-05", "community": "AG",
#  "selection": {"mode": "parameters", "parameters": ["T2M", "PRECTOTCORR"]}}
```

The project ships a fuller skill: https://github.com/cyanheads/nasa-power-mcp-server/blob/main/skills/nasa-power-guide/SKILL.md

Docs: https://github.com/cyanheads/nasa-power-mcp-server
