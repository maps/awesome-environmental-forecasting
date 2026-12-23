---
name: aquaview-mcp
description: AQUAVIEW, a hosted MCP server that searches about 70 ocean and atmosphere data sources and returns rows and file links. Use when looking for NOAA, IOOS, Argo or World Ocean Database data without knowing which server holds it.
license: CC0-1.0
metadata:
  package: github:AQUAVIEW-DAH/mcp
  version: "none"
  checked: "2026-12-23"
  example: ran
---

The server is hosted, so there is nothing to install and public data needs no key. The repository holds documentation, notebooks and skills. Its tool reference lists four tools, but the live server offers eight.

`search_datasets`, `aggregate`, `get_item` and `list_collections` search the catalogue. `list_files` and `get_download_links` reach the original files. `list_data_sources` and `get_data` return measurements from the sources that support it, such as `gadr` (Argo).

Call `list_data_sources` first for variable names and quality modes. In `get_data`, read `returned` before using the rows: `head` means only the first rows came back, so take minimum, maximum and mean from `stats`. Pass `qc`, for example `"good"`, or bad sensor values stay in. `bbox` is a `"west,south,east,north"` string.

```sh
claude mcp add --transport http aquaview https://mcp.aquaview.org/mcp
# then call get_data with:
# {"source": "gadr", "variables": "temperature,salinity,pressure,depth",
#  "bbox": "-160,18,-152,24", "datetime": "2026-03-01/2026-03-31",
#  "depth": "0,200", "qc": "good", "limit": 5}
```

The project ships a set of skills: https://github.com/AQUAVIEW-DAH/mcp/tree/HEAD/skills

Docs: https://github.com/AQUAVIEW-DAH/mcp
