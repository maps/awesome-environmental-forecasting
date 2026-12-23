---
name: geozarr-toolkit
description: geozarr-toolkit, builds and validates GeoZarr attributes in Python. Use when a Zarr store needs CRS and transform metadata, or when checking a store against the GeoZarr conventions.
license: CC0-1.0
metadata:
  package: pypi:geozarr-toolkit
  version: "0.1.2"
  checked: "2026-12-23"
  example: ran
---

The toolkit handles metadata only. Write the arrays with zarr or xarray, then attach the attributes it returns. It needs Python 3.12 or newer.

```python
import zarr
from geozarr_toolkit import create_geozarr_attrs, validate_attrs

attrs = create_geozarr_attrs(
    dimensions=["y", "x"], crs="EPSG:32633",
    transform=[10.0, 0.0, 500000.0, 0.0, -10.0, 5000000.0],
    bbox=[500000.0, 4999000.0, 501000.0, 5000000.0], shape=[100, 100])
root = zarr.open_group("s.zarr", mode="w", attributes=attrs)
root.create_array("b1", shape=(100, 100), chunks=(50, 50), dtype="u2", dimension_names=["y", "x"])
print(validate_attrs(attrs))     # an empty list per convention means valid
```

`transform` is in affine order: pixel width, 0, left edge, 0, negative pixel height, top edge. For a GDAL geotransform, which starts with the left edge, call `from_geotransform(geotransform=..., crs_wkt=..., shape=...)`. `from_rioxarray(da)` reads an existing DataArray.

In a shell, `geozarr validate s.zarr` checks a store and `geozarr info s.zarr --json` describes it. The attributes use the `spatial:`, `proj:` and `multiscales` conventions listed in `zarr_conventions`.

Docs: https://github.com/zarr-developers/geozarr-toolkit
