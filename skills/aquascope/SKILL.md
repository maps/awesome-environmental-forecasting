---
name: aquascope
description: AquaScope, a Python package, command line tool and MCP server for river records and flood statistics. Use when finding gauges worldwide, fetching flow or estimating return periods, also from an agent.
license: CC0-1.0
metadata:
  package: pypi:aquascope
  version: "1.7.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install aquascope`. For the MCP server, install `"aquascope[mcp]"` and run `claude mcp add aquascope -- aquascope mcp`. Its tools include `find_stations`, `get_timeseries`, `analyze_station`, `flood_frequency` and `flow_forecast`.

```python
from aquascope import find_stations
from aquascope.explore import fetch_series
from aquascope.api import flood_analysis

gauges = find_stations(bbox=(-0.5, 51.3, 0.3, 51.7), variable="discharge", sources=["uk_ea"])
g = next(s for s in gauges if "Kingston" in s.name)
rec = fetch_series(g.source, g.station_id, years=30)     # dict: series, unit, note
fit = flood_analysis(rec["series"], method="gev", return_periods=[10, 100])
print(fit.return_periods, fit.confidence_intervals)      # 90 % interval
```

The box is west, south, east, north. Read `rec["note"]`: records come from the project's own archive first, which can be weeks old, so pass `prefer_archive=False` for the agency's latest. `method` also takes `lp3`, whose interval stays at 90 % whatever `ci_level` you pass, `gumbel` and `gev_lmoments`, which return no interval, and `gpd`, which needs a `threshold`. The MCP `find_stations` tool returns 25 gauges unless you raise its limit (200 at most).

Most sources need no key. `USGS_API_KEY` raises the USGS limit, and Brazil's ANA needs credentials. River reaches and 15-day forecasts from GEOGLOWS and GloFAS are model output. The project says its Bulletin 17C fit does not yet match published examples with low outliers, so check design floods elsewhere.

Docs: https://rekin226.github.io/aquascope/
