---
name: geotessera
description: geotessera, the Python reader for TESSERA satellite embeddings. Use when sampling TESSERA at points, reading a region or patch, exporting GeoTIFFs, or replacing the old tile downloads.
license: CC0-1.0
metadata:
  package: pypi:geotessera
  version: "0.11.1"
  checked: "2026-12-23"
  example: ran
---

Use `GeoTesseraZarr`, which streams what you ask for. The older `GeoTessera` class downloads NPY tiles, which are deprecated and will be removed. Python 3.12 or newer is required.

```python
# pip install geotessera
from geotessera import GeoTesseraZarr

gt = GeoTesseraZarr()                                        # global v1.1, 2017 to 2025, no login
X = gt.sample_points([(-4.12, 51.08), (-4.10, 51.07)], 2025)     # (n, 128) float32, lon/lat order
block, transform, crs = gt.read_region((-4.12, 51.07, -4.11, 51.075), 2025)   # (rows, cols, 128)
vector, status = gt.probe(-4.12, 51.08, 2025)                # valid, water, nodata or outside
gt.export_geotiffs((-4.12, 51.07, -4.11, 51.075), 2025, "out")
```

Values arrive decoded, on the native UTM grid; classify there and reproject only the result. Pass all points in one `sample_points` call. For large areas loop over `iter_region()`. Both it and `read_region` read only the UTM zone that holds the centre of the box, so split a box that crosses a zone edge, or use `export_geotiffs`, which writes one file per zone. A NaN row means water or no data.

The default changed in 0.11 to `v1.1-dclimate`. The Cambridge v1.1 run, v1.0 and the v2 beta are separate spaces, so keep one dataset per analysis and check `gt.dataset.name`. Choose another with `GeoTesseraZarr(zarr_store_url("v2"))` from `geotessera.registry`; `geotessera info` lists them.

The project ships a fuller skill: https://github.com/ucam-eo/geotessera/blob/main/skills/geotessera/SKILL.md

Docs: https://geotessera.readthedocs.io/en/latest/zarr_quickstart.html
