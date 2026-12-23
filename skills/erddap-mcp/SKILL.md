---
name: erddap-mcp
description: erddap-mcp, an MCP server that searches and reads any ERDDAP data server. Use when an agent needs buoy, glider, ship or satellite ocean data from NOAA, IOOS or another ERDDAP.
license: CC0-1.0
metadata:
  package: pypi:erddap-mcp
  version: "0.1.3"
  checked: "2026-12-23"
  example: ran
---

Needs no key. The six tools are `erddap_list_servers`, `erddap_search_datasets`, `erddap_get_dataset_info`, `erddap_get_all_datasets`, `erddap_get_tabledap_data` and `erddap_get_griddap_data`. For scripts, `erddapy` in Python does the same job.

Three things go wrong in 0.1.3. Pass `response_format: "json"` to both data tools, because the default markdown table comes back with empty cells. Leave `stride` at 1, because any other value makes ERDDAP answer HTTP 400; ask for a smaller box to cut the size. Pass `server_url` on every info and data call, although the README examples omit it.

Variable names are case sensitive (`WVHT`), so read them from `erddap_get_dataset_info` first. A wrong name returns text saying the server may be unavailable. `erddap_get_tabledap_data` returns at most `limit` rows, 1000 by default, and still reports `truncated: false`, so raise `limit` and treat a result of exactly `limit` rows as cut short. JSON output also stops at `max_records`, 2000 by default, and that cut does set `truncated`.

```sh
claude mcp add erddap -- uvx erddap-mcp
# then call erddap_get_tabledap_data with:
# {"server_url": "https://coastwatch.pfeg.noaa.gov/erddap",
#  "dataset_id": "cwwcNDBCMet",
#  "variables": ["station", "time", "WVHT", "WTMP"],
#  "constraints": {"station=": "46026", "time>=": "2026-12-20T00:00:00Z"},
#  "limit": 5, "response_format": "json"}
```

Docs: https://github.com/oceanmodeling/ocean-mcp/tree/HEAD/servers/erddap-mcp
