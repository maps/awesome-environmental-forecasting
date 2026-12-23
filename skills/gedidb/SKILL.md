---
name: gedidb
description: gediDB, a Python client for a public cloud database of GEDI canopy height, cover and biomass footprints. Use when you need GEDI shots for an area without downloading HDF5 granules.
license: CC0-1.0
metadata:
  package: pypi:gedidb
  version: "2026.11.19"
  checked: "2026-12-23"
  example: ran
---

Reading the public database needs no login. Use the version 3 bucket below; the version 2 bucket, `dog-ext.gedidb.gedi-l2-l4-v002.0`, is no longer updated and exists to reproduce older work. Low-quality L2A and L2B shots, and shots over water or mostly urban land, were already removed when the database was built, so an L2A filter changes nothing. Biomass was not screened: for `agbd`, add `l4a_quality_flag_rel3="== 1"`. In the example area that keeps 4,014 of 11,662 shots and lowers mean biomass from 90 to 57 Mg/ha. V3 drops some orbits that V2 kept, mostly in 2024 and 2025.

Ask for one height percentile as `"rh:98"`; the column comes back as `rh_p98`. The raw name `rh_98` is off by one and raises an error. Quality filters are keyword arguments holding a comparison as text, and malformed ones now raise an error. `get_data()` returns an xarray `Dataset` by default and `None` when nothing matches. GEDI covers 56° S to 56° N.

```python
# pip install gedidb
import geopandas as gpd, gedidb as gdb
from shapely.geometry import box
provider = gdb.GEDIProvider(storage_type="s3", url="https://s3.gfz.de",
                            s3_bucket="dog-ext--gedidb--gedi-l2-l4-v003")
roi = gpd.GeoDataFrame(geometry=[box(10.40, 51.05, 10.50, 51.12)], crs="EPSG:4326")
df = provider.get_data(variables=["rh:98", "agbd"], geometry=roi,
                       start_time="2020-01-01", end_time="2021-12-31",
                       return_type="dataframe", l4a_quality_flag_rel3="== 1")
```

Docs: https://gedidb.readthedocs.io/en/latest/
