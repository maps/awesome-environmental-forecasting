---
name: gbif-biodiversity-mcp-server
description: gbif-biodiversity-mcp-server, an MCP server for GBIF species names, occurrence records and datasets. Use when an agent should match a taxon, count or map records, or trace who published them.
license: CC0-1.0
metadata:
  package: npm:@cyanheads/gbif-biodiversity-mcp-server
  version: "0.8.4"
  checked: "2026-12-23"
  example: ran
---

Needs Node 24 or newer, or Bun, and no key. On Node 18 it exits at start. Thirteen read-only tools cover matching, species, occurrences, facets, datasets and publishers.

Names match the old GBIF Backbone by default and return an integer `taxonKey`. The `rgbif` and `pygbif` packages now default to the Catalogue of Life, so their keys look different. To use that here, pass `checklistKey` `7ddf754f-d193-4cc9-b351-99906754a03b` and give the returned text key to the occurrence tools as `checklistTaxonKey`, with the same `checklistKey`.

Check `matchType` before you use a key: `HIGHERRANK` means only a wider group matched, which can be the genus or the whole kingdom. `gbif_occurrence_facets` gives counts by year, country or species without fetching records. Search pages stop near 100,000 records, so use a GBIF download for a full set.

```sh
claude mcp add gbif -- npx -y @cyanheads/gbif-biodiversity-mcp-server@latest
# or the public hosted copy:
claude mcp add --transport http gbif https://gbif-biodiversity.caseyjhand.com/mcp
# then call:
# gbif_match_species      {"name": "Panthera onca"}
# gbif_search_occurrences {"taxonKey": 5219426, "country": "BR", "limit": 2}
```

The project ships a fuller skill: https://github.com/cyanheads/gbif-biodiversity-mcp-server/blob/main/skills/gbif-biodiversity-guide/SKILL.md

Docs: https://github.com/cyanheads/gbif-biodiversity-mcp-server
