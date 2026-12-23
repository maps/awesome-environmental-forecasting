---
name: aef-loader
description: aef-loader, a Python reader that opens AlphaEarth embeddings as a lazy data cube. Use when stacking several years or UTM zones of AlphaEarth tiles in xarray without Earth Engine.
license: CC0-1.0
metadata:
  package: pypi:aef-loader
  version: "0.3.1"
  checked: "2026-12-23"
  example: ran
---

It finds the tiles for a box and opens them as virtual Zarr, so nothing downloads until you load a slice. For one small window from one tile, reading the VRT with rasterio is simpler.

```python
# pip install aef-loader
import asyncio
from aef_loader import AEFIndex, DataSource, VirtualTiffReader
from aef_loader.utils import dequantize_aef

async def main():
    index = AEFIndex(source=DataSource.SOURCE_COOP)    # no login
    await index.download(); index.load()
    tiles = await index.query(bbox=(-4.25, 51.10, -4.24, 51.11), years=(2024, 2025))
    async with VirtualTiffReader() as reader:
        tree = await reader.open_tiles_by_zone(tiles)
        cube = tree["30N"].dataset.embeddings          # (time, band, y, x), int8
        # the box in the tile's UTM coordinates, y from south to north
        return dequantize_aef(cube.sel(x=slice(412500, 413100), y=slice(5661700, 5662800)).load())
z = asyncio.run(main())
```

`years` is a first and last year, inclusive. The query returns whole tiles of 8192 by 8192 pixels, so convert your box to the zone's coordinates with `pyproj`, crop with `sel`, and load inside the `async with` block. The first rows and columns are the tile's south-west corner, which may hold no data. The tree has one group per UTM zone; `reproject_datatree(tree, geobox)` joins them on one grid. Decode with `dequantize_aef` before computing distances, since the stored scale is squared.

Name the source every time: the default is `DataSource.GCS`, which reads Google's bucket and stops without a `gcp_project`.

Docs: https://aef-loader.readthedocs.io/en/latest/
