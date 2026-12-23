---
name: data-commons-mcp
description: Data Commons MCP, Google server for public statistics. Use when an agent needs population, health, economic or climate figures by country, state or county, or when datacommons-mcp stops working.
license: CC0-1.0
metadata:
  package: url:https://api.datacommons.org/mcp
  version: "none"
  checked: "2026-12-23"
  example: read
---

Connect to the hosted server. The `datacommons-mcp` Python package that older guides start with `uvx` was archived in December 2026.

`/mcp` follows the latest version. For an application, pin `/mcp/v2`, which has four tools: `search_indicators` finds variables for a place or topic, `get_variable_metadata` gives sources and date range, `resolve_entities` returns the Data Commons id of a place or variable, and `get_observations` returns the series. `/mcp/v1` keeps the older child and parent tools and three skills.

Search for the variable first and take ids from the replies. One variable can have several sources, so check the source and dates before comparing places. Get a free key at https://apikeys.datacommons.org for the `api.datacommons.org` domain.

```sh
claude mcp add --transport http datacommons https://api.datacommons.org/mcp/v2 \
  --header "X-API-Key: $DC_API_KEY"
```

Docs: https://docs.datacommons.org/mcp/run_tools.html
