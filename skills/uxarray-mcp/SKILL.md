---
name: uxarray-mcp
description: uxarray-mcp, an MCP server for unstructured climate and ocean model grids (MPAS, ICON, E3SM, UGRID, HEALPix). Use when an agent should inspect, average, compare, remap or plot such a mesh.
license: CC0-1.0
metadata:
  package: pypi:uxarray-mcp
  version: "2026.11.1"
  checked: "2026-12-23"
  example: ran
---

Needs Python 3.12 or newer. It runs on your own files, or on a cluster through Globus Compute, which needs a Globus login. Start with `inspect_dataset`.

A refusal comes back as `outcome: "input_required"` with a repair to apply. Areas need `sphere_radius` (6371000 for Earth). Only `remap` with the conservative method keeps totals, which fluxes need. That method runs on YAC, which pip does not install and you have to build; `endpoint` with `{"action": "check_yac"}` tells you whether it works. Longitudes run from -180 to 180.

In 2026.11.1 a wrong argument returns only "Tool 'compute' execution failed"; the usual cause is the name, since `compute` takes `statistic` and `vector_calc` takes `operation`. `subset` with `shape: "circle"` or `"nearest"` always fails, so use `"bbox"` or `"polygon"`. This version also accepts data that does not fit the grid without a warning, so check the sizes yourself.

```sh
pip install uxarray-mcp && uxarray-mcp doctor
claude mcp add uxarray -- uxarray-mcp serve
# then call (healpix:3 is a built-in test grid):
# inspect_dataset {"grid_path": "healpix:3"}
# compute         {"statistic": "area", "grid_path": "healpix:3", "sphere_radius": 6371000}
# subset          {"shape": "bbox", "grid_path": "healpix:3", "lon_bounds": [-60, 0], "lat_bounds": [20, 60]}
# plot            {"kind": "mesh", "grid_path": "healpix:3"}
```

The project ships a fuller skill: https://github.com/UXARRAY/uxarray-mcp-server/blob/HEAD/src/uxarray_mcp/skills/uxarray-analysis/SKILL.md

Docs: https://github.com/UXARRAY/uxarray-mcp-server
