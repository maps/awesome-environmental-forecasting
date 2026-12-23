---
name: hydromt-sfincs
description: HydroMT-SFINCS, a Python builder for SFINCS compound-flood models. Use when setting up or editing a SFINCS model from elevation, tide, river or rain data, or porting a 1.x build file to 2.0.
license: CC0-1.0
metadata:
  package: pypi:hydromt-sfincs
  version: "2.0.1"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install hydromt-sfincs`. It writes SFINCS input files; running them needs the separate SFINCS executable. Since 2.0 each part of the model is a component with its own `create()`, and the `setup_*` methods are gone.

```python
from hydromt_sfincs import SfincsModel

sf = SfincsModel(root="model", mode="w+")
sf.config.update({"tref": "20260101 000000", "tstart": "20260101 000000", "tstop": "20260102 000000"})
sf.grid.create(x0=500000, y0=4000000, dx=100, dy=100, nmax=100, mmax=100, rotation=0, epsg=32631)
sf.elevation.create(elevation_list=[{"elevation": "dem.tif"}])
sf.mask.create_active(zmin=-20)
sf.mask.create_boundary(btype="waterlevel", zmax=-9)
sf.water_level.create_boundary_points_from_mask(bnd_dist=5000)
sf.water_level.create_timeseries(shape="sine", amplitude=1.0, period=43200)
sf.precipitation.create_uniform(magnitude=5)
sf.write()
```

Read arrays from `sf.grid.data`. `datasets_dep` became `elevation_list`. Build files are YAML with `global:` and a `steps:` list of `component.method` entries, run with `hydromt build sfincs OUT -i build.yml`. Upgrade a data catalog with `hydromt check -d catalog.yml --format v0 --upgrade`. 2.0.1 changes the subgrid `weight_option`: old `"mean"` is `"min-mean"`, old `"all"` is `"mean"`.

Docs: https://deltares.github.io/hydromt_sfincs/
