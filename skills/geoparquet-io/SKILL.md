---
name: geoparquet-io
description: geoparquet-io, the gpio tool that converts, sorts and checks GeoParquet. Use when preparing vector files for cloud reading or validating GeoParquet from a shell or Python.
license: CC0-1.0
metadata:
  package: pypi:geoparquet-io
  version: "1.8.0"
  checked: "2026-12-23"
  example: ran
---

The command is `gpio` (the old `gt` alias was removed in 1.0.0). Output is GeoParquet 1.1 unless you ask for 2.0.

```python
import geoparquet_io as gpio

table = gpio.convert("places.geojson").add_bbox().sort_hilbert()
table.write("sorted.parquet", geoparquet_version="2.0", compression_level=9)
print(gpio.check_all("sorted.parquet").passed())
```

The shell version is `gpio convert places.geojson out.parquet --geoparquet-version 2.0 --compression-level 9 --overwrite`, then `gpio check all out.parquet`.

Since 1.8.0 writes use ZSTD level 15 (`gpio process` uses 9). Commands that wrote at level 3 before, such as `convert` and `sort`, take about 2 to 9 times longer, so pass level 9 or 3 for intermediate files. The `gpio` command now refuses to replace an existing file without `--overwrite`, but `table.write()` in Python still replaces a Parquet file silently. Bare sizes are decimal megabytes. Since 1.7.0 a failed check returns exit status 1, which suits CI. Files with fewer than 8 row groups pass without their spatial order being judged.

It needs Python 3.11 and pins `duckdb<1.6`. Install it in its own environment, apart from anything that uses DuckDB 2.0.

Docs: https://geoparquet.io
