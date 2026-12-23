---
name: roms-tools
description: ROMS-Tools, builds grids, forcing, boundary and initial files for ROMS regional ocean models. Use when setting up a UCLA-ROMS or Rutgers ROMS domain, or porting ROMS-Tools 4 scripts to version 5.
license: CC0-1.0
metadata:
  package: pypi:roms-tools
  version: "5.6.0"
  checked: "2026-12-23"
  example: ran
---

Start with a grid, and write its vertical settings out in full. `size_x` and `size_y` are in kilometres.

```python
from roms_tools import Grid

grid = Grid(nx=20, ny=20, size_x=400, size_y=400, center_lon=-20, center_lat=60, rot=0,
            N=20, theta_s=5.0, theta_b=2.0, hc=300.0)
grid.save("grid.nc")
grid.to_yaml("grid.yaml")
again = Grid(filename="grid.nc")
```

Since 5.5.0 `Grid(filename=...)` leaves out any of `N`, `theta_s`, `theta_b` and `hc` that the file lacks, so pass them yourself. Rebuild grids and forcing made with 2.1.0 to 5.4.0 when the xi axis points west, because their `angle` was off by 180 degrees.

In version 5 `BoundaryForcing` takes one physics `source` and a `bgc_sources` list, and the `type` argument is gone. Pass `bgc_model=BGCMarbl` with any biogeochemical source, here and in `InitialConditions`. `save(physics_filepath, bgc_filepaths)` returns two lists. Since 5.4.0 NaN at an ocean point raises `ValueError`.

Use `convention="myroms"` for Rutgers ROMS files.

Docs: https://roms-tools.readthedocs.io/en/latest/
