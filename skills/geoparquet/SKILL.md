---
name: geoparquet
description: GeoParquet 2.0, the specification for vector data in Parquet. Use when writing or checking GeoParquet files, choosing a version, or meeting native GEOMETRY columns.
license: CC0-1.0
metadata:
  package: github:opengeospatial/geoparquet
  version: "2.0.0"
  checked: "2026-12-23"
  example: ran
---

Version 2.0 stores each geometry column as Parquet's own `GEOMETRY` or `GEOGRAPHY` type, holding WKB. `"WKB"` is the only allowed `encoding`; the GeoArrow encodings from 1.1 are gone. The coordinate system sits on the Parquet type's `crs` property and is repeated as PROJJSON in the `geo` metadata.

Common writers still default to an older version, so ask for 2.0:

```python
import geopandas, duckdb
gdf = geopandas.read_file("places.geojson")
gdf.to_parquet("places.parquet", schema_version="2.0.0")

con = duckdb.connect()
con.sql("INSTALL spatial; LOAD spatial;")
con.sql("""COPY (SELECT * FROM 'places.parquet') TO 'places_duckdb.parquet'
           (FORMAT PARQUET, GEOPARQUET_VERSION 'V2')""")
```

GeoPandas 1.2.1 writes 1.1.0 by default and DuckDB 2.0 writes 1.0.0. Keep 1.1 when a consumer cannot read native geometry types. On `GEOGRAPHY` columns the `edges` value names the algorithm, such as `vincenty` or `karney`. A `crs` of `srid:0` means the coordinate system is unknown. The bounding-box column is optional.

Docs: https://geoparquet.org/
