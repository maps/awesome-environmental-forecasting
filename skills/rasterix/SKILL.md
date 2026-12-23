---
name: rasterix
description: rasterix, a raster index and rasterisation functions for xarray. Use when selecting or aligning rasters by affine transform, or computing zonal statistics with groupby.
license: CC0-1.0
metadata:
  package: pypi:rasterix
  version: "0.3.0"
  checked: "2026-12-23"
  example: ran
---

```python
import rasterix
from rasterix.rasterize import rasterize

ds = rasterix.assign_index(ds, x_dim="x", y_dim="y")
print(ds.xindexes["x"].bbox)
ds.sel(x=500105, y=4999905, method="nearest")

zones = rasterize(ds, polys[["geometry"]], engine="rasterio")
means = ds["dem"].groupby(zones.rename("zone")).mean()
```

`assign_index` takes the transform from the `GeoTransform` attribute of a `spatial_ref` variable, which rioxarray writes, and otherwise works it out from the x and y coordinates. The index computes coordinates from that transform, so x and y arrays are never stored and floating-point drift cannot break alignment.

`rasterize` returns the row number of each polygon in the GeoDataFrame, counted from 0. Pass the geometry column alone, as above; with other columns it fails with a "cannot select an axis to squeeze out" error. Cells outside every polygon get the value `len(polys)`, so drop that last group from the zonal result. It needs GeoPandas and one engine (`rasterio`, `rusterize`, or `exactextract` with `sparse`), and none of these is installed with rasterix. Put the raster and polygons in the same CRS first.

For global longitude grids pass `x_period=360` so that selections can cross the edge. Set the CRS itself with xproj.

Docs: https://rasterix.readthedocs.io/en/latest/
