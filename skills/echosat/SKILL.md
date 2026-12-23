---
name: echosat
description: ECHOSAT, global 10 m tree-height maps for each year from 2018 to 2024. Use when measuring canopy height change, forest growth or loss over several years at one place.
license: CC0-1.0
metadata:
  package: github:AI4Forest/ECHOSAT
  version: "none"
  checked: "2026-12-23"
  example: ran
---

One model produced all seven years together, so heights can be compared between years. The maps are open two ways. GeoTIFFs at echosat.uni-muenster.de need no login. The Earth Engine asset `projects/ai4forest/assets/echosat` is an image collection; call `.mosaic()` on it.

In the GeoTIFFs, bands 1 to 7 are 2018 to 2024, values are integer centimetres, and nodata is -9999. Files are named by UTM zone and latitude band: Sentinel-2 tile T32TXP lies in `ECHOSAT_T32T_zstd.tif`. They run to tens of gigabytes, so read a window over HTTP, and set `GDAL_DISABLE_READDIR_ON_OPEN` as below or the read fails. They hold reduced-size overviews, so for a quick look at a large area pass a small `out_shape` to `read`. Data are CC BY 4.0; the repository's Apache-2.0 licence covers the training code.

```python
# pip install rasterio
import rasterio
from rasterio.warp import transform
from rasterio.windows import Window
url = "https://echosat.uni-muenster.de/ECHOSAT_T32T_zstd.tif"
with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"), rasterio.open(url) as src:
    x, y = transform("EPSG:4326", src.crs, [10.2], [47.6])
    row, col = src.index(x[0], y[0])
    h = src.read(window=Window(col, row, 100, 100), masked=True) / 100   # metres
print(dict(zip(range(2018, 2025), h.mean(axis=(1, 2)))))
```

Docs: https://github.com/AI4Forest/ECHOSAT
