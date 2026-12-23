---
name: topozarr
description: topozarr, writes multiscale Zarr pyramids from xarray for web maps. Use when a gridded dataset must display at several zoom levels in a browser, or when appending time steps to such a store.
license: CC0-1.0
metadata:
  package: pypi:topozarr
  version: "0.4.4"
  checked: "2026-12-23"
  example: ran
---

The dataset needs a CRS, assigned through xproj, before you build the pyramid. `create_pyramid` only plans the levels, and `write` computes them.

```python
import xarray as xr
import xproj                      # registers ds.proj
from topozarr import create_pyramid

ds = ds.drop_encoding().proj.assign_crs(spatial_ref="EPSG:4326")
pyramid = create_pyramid(ds, levels="auto", x_dim="lon", y_dim="lat", method="mean")
print(pyramid.summary())          # sizes and memory, reads no data
pyramid.write("pyramid.zarr")
xr.open_datatree("pyramid.zarr", engine="zarr", consolidated=False)
```

Level `0` is full resolution and each later level halves both dimensions, or pass `factors=[1, 4, 16]` in place of `levels`. For class codes use `method="mode"` or `"nearest"`, since averaging invents classes. With `mean`, integer variables keep their type and round.

To add time steps, build a pyramid from the new data and call `write(store, mode="a", append_dim="time")`. The default `mode="w"` replaces the store. Curvilinear grids with 2-D coordinates raise an error, so regrid them first.

Docs: https://carbonplan.github.io/topozarr/
