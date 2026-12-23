---
name: usgs-mcp
description: usgs-mcp, an MCP server for USGS river gauges. Use when an agent needs current streamflow, flood stage, annual peaks or flow statistics for a US river. Check the shutdown note first.
license: CC0-1.0
metadata:
  package: pypi:usgs-mcp
  version: "0.1.2"
  checked: "2026-12-23"
  example: ran
---

Check that it still answers before you rely on it. Version 0.1.2 reads `waterservices.usgs.gov`, which USGS shuts down on 22 February 2027, with planned slowdowns and outages from January. For anything that must keep running, use `dataretrieval.waterdata` in Python or the `read_waterdata` functions in R's `dataRetrieval`, which use the replacement service.

No key is needed. Find a gauge with `usgs_find_nearest_sites` or `usgs_find_sites`, then pass its number as text, because the leading zero matters. Discharge (`00060`, the default parameter) is in cubic feet per second and gauge height (`00065`) in feet.

`usgs_get_flood_status` compares the stage with National Weather Service flood levels. The markdown output of `usgs_get_instantaneous_values` shows only the last 20 readings, so ask for `response_format: "json"`, which returns the newest 2000 unless you raise `max_points`. A value of `-999999` means no reading, for example because of ice. Recent values marked `P` are provisional.

```sh
claude mcp add usgs -- uvx usgs-mcp
# then call:
# usgs_find_nearest_sites       {"latitude": 38.95, "longitude": -77.13}
# usgs_get_instantaneous_values {"site_number": "01646500", "period": "P7D"}
# usgs_get_flood_status         {"site_number": "01646500"}
# usgs_get_peak_streamflow      {"site_number": "01646500"}
```

Docs: https://github.com/oceanmodeling/ocean-mcp/tree/HEAD/servers/usgs-mcp
