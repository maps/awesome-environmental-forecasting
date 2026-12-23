---
name: eopf-geozarr
description: eopf-geozarr, converts Sentinel-1, 2 and 3 products to GeoZarr with overviews. Use when turning EOPF Zarr or SAFE products into cloud-ready multiscale stores, or validating one.
license: CC0-1.0
metadata:
  package: pypi:eopf-geozarr
  version: "0.14.0"
  checked: "2026-12-23"
  example: ran
---

There are two routes. The standalone command reads ESA's EOPF Zarr products, such as those at zarr.eopf.copernicus.eu, and needs Python 3.12.

```bash
pip install eopf-geozarr
eopf-geozarr convert in.zarr out.zarr
eopf-geozarr validate out.zarr

# native .SAFE products: Python 3.13 or newer
pip install "eopf-geozarr[cpm]"
eopf convert-geozarr S2B_MSIL2A_20250113T103309_N0511_R108_T32TLQ.SAFE out.zarr
```

`convert` detects Sentinel-2 and Sentinel-3 OLCI and SLSTR inputs and picks their layout, ignoring `--groups` and `--min-dimension` for them. Pass `--no-s2-optimized` or `--no-s3-optimized` with `--groups` to use the general path. Sentinel-1 GRD products need `--groups` and `--gcp-group`. Terrain-corrected Sentinel-1 backscatter in GeoTIFFs goes through `eopf-geozarr ingest-s1`.

Output keeps the native projection and the packed integers with CF `scale_factor` and `add_offset`, so open it with xarray to get reflectance. Sentinel-2 bands sit in groups by resolution, from `r10m` to `r720m`. For an S3 target the `eopf` route writes locally first when given `--stage-output`.

Docs: https://eopf-explorer.github.io/data-model/
