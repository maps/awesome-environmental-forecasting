---
name: earthdata-mcp
description: earthdata-mcp, NASA MCP server for the Earthdata catalogue. Use when finding a NASA dataset, checking that files exist for a place and date, or getting its variables, services or citations.
license: CC0-1.0
metadata:
  package: url:https://cmr.earthdata.nasa.gov/mcp/v1
  version: "none"
  checked: "2026-12-23"
  example: ran
---

The server is hosted by NASA over streamable HTTP and searching needs no login. Set a 60 second timeout.

Work in this order. `get_keywords` turns everyday words into NASA terms. `get_collections` finds datasets and returns a `concept_id`. `get_granules` takes that as `collection_concept_id` with dates and `spatial_wkt_geometry`, and shows whether files exist; do this before promising data, because collections often claim global coverage they lack. `get_variables` gives scale, offset and fill values, and `get_services` lists OPeNDAP and Harmony access. Pass `fields` and `limit` to keep answers short, and `next_cursor` back as `cursor` for more.

The hosted server searches only. Download with the `earthaccess` Python package and a free Earthdata login. The repository describes newer tools that the endpoint did not list on 23 December 2026.

```sh
claude mcp add --transport http earthdata https://cmr.earthdata.nasa.gov/mcp/v1
```

Docs: https://nasa.github.io/earthdata-mcp/
