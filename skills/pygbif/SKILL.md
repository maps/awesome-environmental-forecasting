---
name: pygbif
description: pygbif, the Python client for GBIF species occurrences and names. Use when matching taxon names, searching or downloading GBIF records from Python, or when old code passes numeric GBIF taxon keys.
license: CC0-1.0
metadata:
  package: pypi:pygbif
  version: "0.7.0"
  checked: "2026-12-23"
  example: ran
---

Since 0.7.0 (October 2026) name matching, `occurrences.search`, `occurrences.count` and `maps.map` use the Catalogue of Life (COL) by default. Taxon keys are text such as `"4CGXQ"`. An integer key still works with a deprecation warning and searches the old GBIF Backbone. The same key as text, `"5219426"`, finds 0 records with no warning. In `occurrences.search`, pass `checklistKey=None` to ask for the Backbone explicitly. Convert old keys with `species.gbif_to_col()`.

`species.name_backbone()` takes `scientificName=` and returns nested data, so the key is at `["usage"]["key"]`. Check `["diagnostics"]["matchType"]`: `NONE` means no match and `HIGHERRANK` means it matched only a higher group, which can be as broad as Animalia.

`species.name_lookup()`, `name_suggest()` and `name_usage()` are deprecated because they mainly use the Backbone. Searches need no account and return 300 records unless you page with `offset`. `occurrences.download()` needs a free GBIF login.

```python
# pip install pygbif
from pygbif import species, occurrences
m = species.name_backbone(scientificName="Panthera onca")
key = m["usage"]["key"]                               # "4CGXQ"
r = occurrences.search(taxonKey=key, country="BR", hasCoordinate=True, limit=5)
print(r["count"], len(r["results"]))
print(species.gbif_to_col(5219426)["usage"]["key"])   # old key to COL key
```

Docs: https://pygbif.readthedocs.io/en/latest/
