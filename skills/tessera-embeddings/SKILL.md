---
name: tessera-embeddings
description: TESSERA v1.1, annual 128-band land embeddings at 10 m for 2017 to 2025. Use when choosing an openly licensed embedding dataset, or opening the TESSERA Zarr store without its Python client.
license: CC0-1.0
metadata:
  package: url:https://source.coop/tessera/tessera
  version: "1.1"
  checked: "2026-12-23"
  example: ran
---

TESSERA covers all land, needs no login and is CC0. The `geotessera` package is the simplest reader; the store also opens with plain Zarr, one group per UTM zone. Bands are int8 with a scale for each pixel, so multiply before use.

```python
# pip install zarr fsspec aiohttp pyproj
import zarr
from pyproj import Transformer
lon, lat, year = -4.12, 51.08, 2025
zone = int((lon + 180) // 6) + 1
g = zarr.open_group("https://data.source.coop/tessera/tessera/zarr/v1.1-dclimate", mode="r")[f"utm{zone:02d}"]
x, y = Transformer.from_crs(4326, 32600 + zone, always_xy=True).transform(lon, lat)
res, _, x0, _, _, y0 = g.attrs["spatial:transform"]
row, col, t = int((y0 - y) // res), int((x - x0) // res), year - 2017
vector = g["embeddings"][t, :, row, col] * g["scales"][t, row, col]      # 128 float32
```

Use v1.1 from the dClimate run, the complete one. The Cambridge v1.1 run, v1.0 and the v2 beta each have their own embedding space, so train and predict within one of them. The old NPY tiles are deprecated. AWS Open Data carries an Icechunk copy at `s3://tessera-embeddings/v1.1/dclimate.icechunk`; its registry page gives the licence as CC-BY-SA, where the project says CC0.

Source Cooperative describes its access methods for agents at https://source.coop/llms.txt.

Docs: https://geotessera.org/blog/2026-10-05-geotessera-0-11
