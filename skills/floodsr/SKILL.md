---
name: floodsr
description: floodsr, a command line tool that sharpens coarse flood depth rasters 16 times with a DEM and a pretrained network. Use when downscaling a flood depth grid, for example 32 m to 2 m.
license: CC0-1.0
metadata:
  package: pypi:floodsr
  version: "0.2.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pipx install floodsr` (Python 3.12 or newer).

```bash
floodsr models list
floodsr models fetch ResUNet_16x_DEM          # 24 MB, no login
floodsr tohr --in depth_32m.tif --dem dem_2m.tif --out depth_2m.tif
floodsr doctor
```

The network scales by exactly 16, so the DEM needs cells one sixteenth the size of the depth grid. Depths are in metres in a projected CRS. The two rasters must share that CRS unless you pass `--crs-policy use-dem` or `use-lores`.

By default depths above 5 m are capped (`--max-depth`) and depths under 0.01 m become 0 (`--min-depth-threshold`), so deep channels are cut. `--max-depth` also sets how every depth is scaled for the network, so raising it can change shallow areas too: compare the result with a default run. In Canada, `--fetch-hrdem` downloads the national DEM in place of `--dem`.

`--model-version CostGrow_Terrain` is a rules-based method for river floods that needs PCRaster. Rasters too large for memory need the GDAL Python bindings. `floodsr doctor` reports which of these are present.

Docs: https://floodsr.readthedocs.io/en/latest/
