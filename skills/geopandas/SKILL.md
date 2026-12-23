---
name: geopandas
description: GeoPandas, vector data in pandas. Use when buffering, gridding, plotting or saving vector layers in Python, or updating code written for GeoPandas before 1.2.
license: CC0-1.0
metadata:
  package: pypi:geopandas
  version: "1.2.1"
  checked: "2026-12-23"
  example: ran
---

```python
import geopandas as gpd
from shapely.geometry import Point

gdf = gpd.GeoDataFrame({"site": ["a", "b"]}, crs=4326,
                       geometry=[Point(-4.2, 51.1), Point(-4.0, 51.2)]).to_crs(32630)
buf = gdf.buffer(1000, quad_segs=8)
grid = buf.make_grid(500)
gdf.to_file("sites.gpkg")
print(gpd.read_file_info("sites.gpkg")["features"])
gdf.to_parquet("sites.parquet", schema_version="2.0.0")
```

Project to a metric system before buffering, as distances are in the units of the CRS. `quad_segs` replaces `resolution`, which gives a deprecation warning since 1.2.0.

New in 1.2.0: `make_grid` (squares or hexagons, returning centres, corners or polygons, and only those that touch the geometries unless you pass `intersect=False`) and `read_file_info`, which reads a file's summary without loading it. Static plotting was rewritten, so legends and axis labels change; `plot()` now takes `tiles=` for a basemap, which needs contextily. Pass `rng=` to `sample_points` for repeatable points: the old `seed=` is ignored without a warning. Python 3.11 is the minimum.

`to_parquet` needs pyarrow, which pip does not install with GeoPandas, and writes GeoParquet 1.1.0 unless you pass `schema_version`.

Docs: https://geopandas.org/en/stable/
