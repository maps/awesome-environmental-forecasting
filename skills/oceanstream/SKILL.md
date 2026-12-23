---
name: oceanstream
description: oceanstream, a command-line tool that turns ship, uncrewed-vessel and mooring data into GeoParquet, Zarr and STAC. Use when converting cruise tracks, echosounder, multibeam or ADCP files for cloud use.
license: CC0-1.0
metadata:
  package: pypi:oceanstream
  version: "1.0.0"
  checked: "2026-12-23"
  example: ran
---

Give it a folder of raw files, a campaign ID and a provider. It writes GeoParquet partitioned by latitude and longitude bins.

```bash
oceanstream process geotrack convert --input-source raw --output-dir out \
  --campaign-id DEMO_2026 --provider generic --yes
```

```python
import geopandas as gpd
track = gpd.read_parquet("out/DEMO_2026",
                         ignore_prefixes=[".", "_", "stac", "tiles", "heatmaps"])
```

The `ignore_prefixes` list keeps GeoPandas away from the STAC and tile files in the same folder.

Use `--provider noaa_pmel` for Saildrone data; `saildrone` still works as an alias for it. Other providers include `r2r`, `ooi`, `emso`, `emodnet`, `cmems` and `plocan`. Track conversion is in the base install, so old `geotrack` and `geo` extras are gone.

Install the `echodata` extra in its own environment, because it brings a fork that takes over the `echopype` module name. The `echodata` and `multibeam` extras need Python 3.12 or later; on 3.11 pip installs them without their main reader and gives no error. Track map tiles need `tippecanoe` and `pmtiles` on the path.

Docs: https://github.com/OceanStreamIO/oceanstream-cli/tree/main/docs
