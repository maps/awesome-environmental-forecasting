---
name: xarray-sql
description: xarray-sql, SQL queries over xarray datasets. Use when joining or aggregating gridded data with SQL, or querying a dataset from DuckDB, and returning xarray results.
license: CC0-1.0
metadata:
  package: pypi:xarray-sql
  version: "0.8.0"
  checked: "2026-12-23"
  example: ran
---

The repository moved from `alxmrs` to `xqlsystems`; the package name is unchanged.

```python
import xarray_sql as xql

ctx = xql.Context()
ctx.from_dataset("era5", ds, chunks=dict(time=24))
out = ctx.sql("""
  SELECT lat, lon, AVG(t2m) - 273.15 AS t_c FROM era5
  WHERE time >= TIMESTAMP '2024-01-02'
  GROUP BY lat, lon ORDER BY lat, lon
""").to_dataset(template=ds)
```

`ds` is any xarray Dataset. Each grid cell becomes a row, with coordinates as columns. Name the columns you need, since `SELECT *` expands every variable. `template=ds` restores coordinates and attributes. When variables have different dimensions the dataset splits into several tables, which `table_names` lets you name.

For DuckDB, call `xql.register(con, "era5", ds, chunks=dict(time=24))` and convert the result with `xql.to_dataset(rel, template=ds)`.

`ctx.prepare(sql)` returns a function you can call with another dataset, such as `q(era5=ds2)`. Since 0.7.1 a prepared query raises an error once its table has been replaced; prepare it again. Version 0.7 needs DataFusion 55.

Docs: https://xqlsystems.github.io/xarray-sql/latest/
