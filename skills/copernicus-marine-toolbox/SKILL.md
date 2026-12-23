---
name: copernicus-marine-toolbox
description: copernicusmarine, the client for Copernicus Marine ocean data such as GLORYS12 currents, waves and biogeochemistry. Use when subsetting or opening ocean model or satellite data by box, polygon, depth and date.
license: CC0-1.0
metadata:
  package: pypi:copernicusmarine
  version: "2.5.3"
  checked: "2026-12-23"
  example: read
---

Version 1 is out of support. The 2026 releases add three things worth using. `polygons_file` (2.5.0) clips to a GeoJSON, shapefile, GeoPackage or KML and needs the `extra` install. `subset_split_on` (2.3.0) writes one file per variable, or per hour, day, month or year. A box may cross the 180 degree line when `minimum_longitude` is larger than `maximum_longitude`. Reversed limits on any other axis now raise an error. It needs Python 3.10 or newer.

Run `copernicusmarine login` once with a free account. `describe` works without one: `copernicusmarine.describe(product_id="GLOBAL_MULTIYEAR_PHY_001_030")` lists dataset IDs and versions, so look the ID up there. Pass `dataset_version` to keep a study on one version. `open_dataset` takes the same area arguments and returns a lazy xarray dataset.

```python
# pip install "copernicusmarine[extra]"
import copernicusmarine

copernicusmarine.subset(
    dataset_id="cmems_mod_glo_phy_my_0.083deg_P1D-m",
    dataset_version="202311",
    variables=["thetao", "uo", "vo"],
    polygons_file="bay.geojson",
    start_datetime="2024-06-01", end_datetime="2024-06-30",
    minimum_depth=0, maximum_depth=10,
    output_filename="bay.nc")
```

Docs: https://toolbox-docs.marine.copernicus.eu/en/stable/
