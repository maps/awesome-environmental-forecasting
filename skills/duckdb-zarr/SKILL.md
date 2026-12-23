---
name: duckdb-zarr
description: duckdb-zarr, a DuckDB extension that reads Zarr stores as SQL tables. Use when aggregating or joining gridded Zarr data in DuckDB without loading xarray.
license: CC0-1.0
metadata:
  package: duckdb:zarr
  version: "0.2.2"
  checked: "2026-12-23"
  example: ran
---

The community extension is called `zarr`. Each group of arrays that share dimensions becomes one table, with a row per grid cell.

```sql
INSTALL zarr FROM community;
LOAD zarr;
SELECT table_name, dims, data_vars FROM read_zarr_tables('t.zarr');
SELECT date_trunc('day', time) AS day, avg(t2m) AS t2m
FROM read_zarr('t.zarr')
WHERE time >= TIMESTAMP '2024-01-02' AND lat BETWEEN 2 AND 5
GROUP BY day;
```

A store with several tables needs `dims := ['time','lat','lon']` or `table_name := '...'`, and a nested store needs `group_path := '...'` because only the root group is read. To limit chunks explicitly, pass `bounds := [['lat', '2', '5']]` with every element as text.

Since 0.2.0 CF time coordinates come back as `TIMESTAMP`, so compare them with timestamps. `decode_times := false` returns the stored numbers. Calendars such as `noleap` and `360_day` stay as numbers. Since 0.2.0 `read_zarr_tables` is the name for `read_zarr_groups`.

Stores on HTTP, S3, GCS or Azure need consolidated metadata. The extension reads only.

Docs: https://github.com/xqlsystems/duckdb-zarr
