---
name: duckdb-raster
description: duckdb-raster, a DuckDB extension that reads and writes GeoTIFF and other rasters in SQL. Use when computing band maths, zonal statistics or point samples from rasters inside DuckDB.
license: CC0-1.0
metadata:
  package: duckdb:raster
  version: "1.8.1"
  checked: "2026-12-23"
  example: ran
---

The community extension is called `raster`. `RT_Read` returns one row per tile with a column per band, `databand_1` onward. `RT_ReadCells` returns one row per pixel.

```sql
INSTALL raster FROM community;
LOAD raster; LOAD spatial;
SELECT RT_Stats('dem.tif', 0, ST_GeomFromText('POLYGON((0 0, 500 0, 500 500, 0 500, 0 0))'));
SELECT RT_CoordValue('dem.tif', 0, 105.0, 105.0, -1.0);
COPY (SELECT geometry, databand_1 * 2 AS b FROM RT_Read('dem.tif'))
TO 'out.tif' WITH (FORMAT RASTER, DRIVER 'COG', SRS 'EPSG:32630',
                   GEOMETRY_COLUMN 'geometry', DATABAND_COLUMNS ['b']);
```

Band arguments count from 0 while column names count from 1. Coordinates and polygons must be in the raster's CRS. Several files read as a mosaic, and `separate_bands := true` makes each file its own band.

Writing over an existing file fails with "Could not rename file". Delete it first or add `USE_TMP_FILE false`. Table functions accept only literal paths, so pass query results through `SET VARIABLE` and `getvariable()`. For public S3 files run `SELECT RT_GdalConfig('AWS_NO_SIGN_REQUEST', 'YES')`.

Docs: https://github.com/ahuarte47/duckdb-raster/blob/main/docs/functions.md
