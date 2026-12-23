---
name: sedonadb
description: SedonaDB, a spatial SQL engine in one process. Use when running spatial joins or zonal statistics over GeoParquet and rasters in Python without a Spark cluster.
license: CC0-1.0
metadata:
  package: pypi:sedonadb
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

SedonaDB runs inside Python with no Spark or Java. Install `"sedonadb[geopandas]"`, because `to_pandas()` needs GeoPandas, pyarrow and geoarrow-pyarrow. It returns a GeoDataFrame when the result has a geometry column and a plain DataFrame otherwise.

```python
import sedonadb

sd = sedonadb.connect()
sd.read_parquet("places.parquet").to_view("places")
sd.sql("""SELECT * FROM places WHERE ST_Intersects(geometry,
          ST_GeomFromText('POLYGON((-5 50, -3 50, -3 52, -5 52, -5 50))', 4326))""").show(3)
sd.sql("""SELECT RS_ZonalStats(RS_FromPath('dem.tif'),
          ST_GeomFromText('POLYGON((0 0, 500 0, 500 500, 0 500, 0 0))', 32630),
          'mean') AS mean_elevation""").show()
```

Give geometry literals the SRID of the column or raster they meet. The import `sedona.db` belongs to the separate `apache-sedona[db]` package.

Raster support arrived in stages: `RS_FromPath` and predicates such as `RS_Intersects` in 0.4.0, then `RS_Clip`, `RS_Value`, `RS_ZonalStats` and raster-to-vector joins in 0.4.1. The README line calling raster "coming soon" is out of date. For public S3 data pass `options={"aws.skip_signature": True, "aws.region": "us-west-2"}` to `read_parquet`.

Docs: https://sedona.apache.org/sedonadb
