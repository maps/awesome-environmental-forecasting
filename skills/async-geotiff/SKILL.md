---
name: async-geotiff
description: async-geotiff, an asynchronous cloud GeoTIFF reader. Use when fetching many windows or tiles from COGs on S3, GCS, Azure or HTTP concurrently in Python.
license: CC0-1.0
metadata:
  package: pypi:async-geotiff
  version: "0.6.0"
  checked: "2026-12-23"
  example: ran
---

Install `obstore` as well; it supplies the stores and is not pulled in for you. Python 3.11 or newer.

```python
import asyncio
from async_geotiff import GeoTIFF, Window
from obstore.store import S3Store

async def main(path):
    store = S3Store("sentinel-cogs", region="us-west-2", skip_signature=True)
    tif = await GeoTIFF.open(path, store=store)
    ov = tif.overviews[-1]
    windows = [Window(col_off=c, row_off=0, width=256, height=256) for c in (0, 256)]
    return await asyncio.gather(*[ov.read(window=w) for w in windows])
```

`path` is the object key inside the bucket. `tif.overviews` runs from finest to coarsest, and you choose the level yourself: the library does no resampling, reprojection or automatic overview selection. Use rasterio or GDAL when you need those.

Each result is a `RasterArray` (called `Array` before 0.4.0). `.data` has shape (bands, rows, columns) and `.as_masked()` applies nodata. Version 0.6.0 requires affine 3, where you combine two transforms with `@` in place of `*`.

Docs: https://developmentseed.org/async-geotiff/latest
