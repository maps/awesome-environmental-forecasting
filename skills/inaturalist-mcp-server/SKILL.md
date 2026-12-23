---
name: inaturalist-mcp-server
description: inaturalist-mcp-server, an MCP server for iNaturalist sightings, taxa and identifications. Use when an agent should list species seen in an area, chart a season, or check how a sighting was identified.
license: CC0-1.0
metadata:
  package: npm:@cyanheads/inaturalist-mcp-server
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Needs Node 24 or newer, or Bun, and no key. It reads public records and cannot identify a photo or reveal hidden coordinates.

Filters take numeric ids. Get a taxon id from `inaturalist_resolve_name` and a place id from `inaturalist_find_places`, and read the returned names, because several places can share one. Use `inaturalist_get_species_counts` for what lives in an area and `inaturalist_get_histogram` for seasonality, before paging through sightings.

Searches, species counts and histograms keep only wild, research-grade records unless you change `quality_grade` and `captive`. Every reply lists the filters it applied, so compare those before comparing counts. Counts follow how many people were looking. For walks past 10,000 records, sort by `id` descending and follow `next_cursor`. Check `obscured` before mapping a point.

```sh
claude mcp add inaturalist -- npx -y @cyanheads/inaturalist-mcp-server@latest
# then call:
# inaturalist_resolve_name        {"q": "monarch butterfly", "limit": 2}
# inaturalist_find_places         {"q": "California", "per_page": 3}   (the US state is id 14, listed third)
# inaturalist_get_histogram       {"taxon_id": 48662, "place_id": 14, "interval": "month_of_year"}
# inaturalist_search_observations {"taxon_id": 48662, "place_id": 14, "d1": "2026-10-01", "per_page": 2}
```

The project ships a fuller skill: https://github.com/cyanheads/inaturalist-mcp-server/blob/main/skills/inaturalist-guide/SKILL.md

Docs: https://github.com/cyanheads/inaturalist-mcp-server
