---
name: earth-index-embeddings
description: Earth Index embeddings V7, one 384-number vector per 320 m Sentinel-2 patch, as open GeoParquet. Use when searching land for places that look alike, or mapping a feature from a few labelled points without Earth Engine.
license: CC0-1.0
metadata:
  package: url:https://source.coop/earthgenome/earthindex-embeddings-v7
  version: "7"
  checked: "2026-12-23"
  example: ran
---

V7 (October 2026) replaces `earthgenome/earthindexembeddings`, which is deprecated. It uses the SSL4EO-S12 model, where the old set used SoftCon, so vectors from the two cannot share an index or be compared.

There is one file per Sentinel-2 tile (MGRS name) and period: `2024-01-01_2025-01-01` and `2025-08-16_2026-08-16`. Coverage runs from about 60.5 S to 70.3 N. The two periods were made from different imagery processing, so part of any difference between them is an artefact. Columns are `id`, `embedding` and `geometry` (patch centre, longitude and latitude). A file is roughly 300 MB in one row group, so download the tile if you will read it more than once. Find tiles for an area at `https://stac.earthgenome.org`, collection `ssl4eo_yearly_embeddings_v7`. The data are CC BY 4.0.

```python
# pip install duckdb pandas
import duckdb

url = ("https://data.source.coop/earthgenome/earthindex-embeddings-v7/"
       "31TDF_2025-08-16_2026-08-16.parquet")
df = duckdb.sql(f"SELECT id, embedding FROM read_parquet('{url}') LIMIT 5").df()
```

Docs: https://source.coop/earthgenome/earthindex-embeddings-v7
