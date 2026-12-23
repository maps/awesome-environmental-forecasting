---
name: duckir
description: DuckIR, a DuckDB extension for filtered vector search on disk. Use when searching embeddings by similarity together with SQL filters, on tables larger than memory.
license: CC0-1.0
metadata:
  package: duckdb:duckir
  version: "0.4.0"
  checked: "2026-12-23"
  example: ran
---

Needs DuckDB 2.0.0 or newer.

```sql
INSTALL duckir FROM community; LOAD duckir;
CREATE TABLE t(id INT, site VARCHAR, e FLOAT[8]);
CREATE INDEX ix ON t USING DUCKIR_VSS (e) WITH (metric = 'cosine');
SELECT id, site FROM t WHERE site = 'site1'
ORDER BY array_cosine_distance(e, [1,0,0,0,0,0,0,0]::FLOAT[8]) LIMIT 3;
```

The index is used only when the distance function matches its metric. The default metric is `l2sq`, which pairs with `array_distance`; `cosine` pairs with `array_cosine_distance`. Run `EXPLAIN` and look for `Duckir Vss Index` to confirm. Store embeddings as a fixed-size `FLOAT[n]` column. Filters in `WHERE` apply during the search, so `LIMIT` still returns that many matching rows.

Vectors are compressed to 8 bits by default, which costs about 1% accuracy. Raise recall with `SET duckir_vss_n_probe = 48`, and inspect indexes with `CALL duckir_vss_index_info()`.

Full-text search is planned for 2027 and absent from 0.4.0; use DuckDB's `fts` extension for that. The project is alpha, and an upgrade may require you to rebuild indexes.

Docs: https://github.com/cwida/DuckIR
