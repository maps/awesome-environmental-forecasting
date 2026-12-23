---
name: stac-mcp
description: stac-mcp, MCP server for STAC catalogues. Use when an agent should search Planetary Computer, Earth Search or another STAC API for scenes by place, date and cloud cover.
license: CC0-1.0
metadata:
  package: pypi:stac-mcp
  version: "6.5.0"
  checked: "2026-12-23"
  example: ran
---

Every tool searches the Microsoft Planetary Computer unless you pass `catalog_url`, for example `https://earth-search.aws.element84.com/v1`. Collection ids differ between catalogues, so call `search_collections` on the one you use.

`search_items` takes `collections`, `bbox` (west, south, east, north), `datetime`, `query`, `intersects`, `ids`, `sortby`, `fields` and `limit`. Text replies name the items and assets only; set `output_format: "json"` for links and paging. Most Planetary Computer links are refused without a signature. Set `sign_assets: true` and start the server with the `planetary-computer` package, as below; without that package the links come back unsigned and the reply does not say so. Ignore `estimate_data_size` in 6.5.0: it answered 0 MB for Sentinel-2, Landsat and elevation searches that had files. `get_capabilities` shows whether a catalogue supports sorting or filters. The server searches; read the files with rasterio or odc-stac.

```sh
claude mcp add stac -- uvx --with planetary-computer stac-mcp
```

Docs: https://github.com/BnJam/stac-mcp
