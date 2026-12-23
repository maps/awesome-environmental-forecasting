---
name: us-drought-monitor-mcp-server
description: us-drought-monitor-mcp-server, an MCP server for weekly U.S. Drought Monitor statistics. Use when an agent needs drought severity, history or rankings for a US state, county, watershed or tribal area.
license: CC0-1.0
metadata:
  package: npm:@cyanheads/us-drought-monitor-mcp-server
  version: "0.3.1"
  checked: "2026-12-23"
  example: ran
---

Run it on Node 26, or use the hosted copy. The package says Node 24 is enough, but there version 0.3.1 starts, lists its tools and then fails every data call with "USDM could not complete the request". No key is needed.

An area is an object: `{"areaType": "state", "aoi": "CO"}`. Counties take `"Boulder County, CO"` or a FIPS code as text, and watersheds also need `hucLevel`. Look names up with `drought_list_reference`.

Cumulative buckets overlap, so `d1_d4` means D1 or worse; ask for `statisticsType: "categorical"` when you need shares that add up. DSCI runs from 0 to 500. Maps are weekly, dated on Tuesday, and start on 4 January 2000. The server reports past conditions and makes no forecast.

```sh
claude mcp add --transport http drought https://us-drought-monitor.caseyjhand.com/mcp
# or locally, with Node 26:
claude mcp add drought -- npx -y @cyanheads/us-drought-monitor-mcp-server@latest
# then call:
# drought_get_current_severity {"area": {"areaType": "state", "aoi": "CO"}}
# drought_get_timeseries       {"areas": [{"areaType": "county", "aoi": "Boulder County, CO"}], "startDate": "2026-10-01", "endDate": "2026-12-15"}
```

The project ships a fuller skill: https://github.com/cyanheads/us-drought-monitor-mcp-server/blob/main/skills/us-drought-monitor-guide/SKILL.md

Docs: https://github.com/cyanheads/us-drought-monitor-mcp-server
