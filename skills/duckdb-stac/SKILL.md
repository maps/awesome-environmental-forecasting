---
name: duckdb-stac
description: duckdb-stac, a DuckDB extension that searches STAC catalogues with SQL. Use when listing collections or finding satellite scenes by area, date and cloud cover from DuckDB.
license: CC0-1.0
metadata:
  package: duckdb:stac
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

The community extension is called `stac`. It returns one row per item, with item properties as top-level columns.

```sql
INSTALL stac FROM community;
LOAD stac;
SELECT id, datetime, "eo:cloud_cover"
FROM STAC_Search('https://earth-search.aws.element84.com/v1/search',
  collections := ['sentinel-2-l2a'], bbox := [-4.3, 51.0, -4.1, 51.2],
  datetime := '2026-06-01T00:00:00Z/2026-06-30T23:59:59Z', max_items := 100)
WHERE "eo:cloud_cover" < 50
LIMIT 3;
```

Pass `STAC_Search` the full `/search` endpoint. `STAC_Collections` takes the API root and `STAC_Read` takes a static catalogue, a local JSON file or an API URL. Quote property names that contain a colon.

`max_items` is the page size, with a default of 10 and usually a maximum of 1000. Raise it for speed and use `LIMIT` to cap the total. If the server answers with a 502 error, lower it: Earth Search managed 200 Sentinel-2 items a page and failed at 500. `datetime` comes back as text, so cast it before date arithmetic. `geometry` is typed EPSG:4326, and `assets` is a map holding the file links.

For a private API, store the login with `CREATE SECRET` of type `http`. The extension reads only.

Docs: https://github.com/ahuarte47/duckdb-stac/blob/main/docs/functions.md
