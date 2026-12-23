---
name: pywatershed
description: pywatershed, the USGS PRMS/NHM hydrologic model in Python. Use when running PRMS processes from control and parameter files, simulating stream temperature, or moving 2.x code to 3.0.
license: CC0-1.0
metadata:
  package: pypi:pywatershed
  version: "3.0.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install pywatershed` (Python 3.12 or 3.13). The wheel carries a two-year Delaware River basin case to try.

```python
import pathlib as pl
import pywatershed as pws
d = pws.constants.__pywatershed_root__ / "data/drb_2yr"
control = pws.Control.load_prms(d / "nhm.control", warn_unused_options=False)
control.options |= {"input_dir": d, "imbalance_behavior": "warn",
                    "netcdf_output_dir": pl.Path("output")}
control.edit_n_time_steps(30)
params = pws.parameters.PrmsParameters.load(d / "myparam.param")
procs = [pws.PRMSSolarGeometry, pws.PRMSAtmosphere, pws.PRMSCanopy, pws.PRMSSnow,
         pws.PRMSRunoff, pws.PRMSSoilzone, pws.PRMSGroundwater, pws.PRMSChannel]
model = pws.Model(procs, control=control, parameters=params)
model.run(finalize=True)
```

3.0 renames `budget_type` to `imbalance_behavior` in every process, in `FlowGraph` and in control options. Budget files are now `<Process>_mass_budget.nc`, the variable `seg_width` is `seg_flow_width`, and `process.mass_budget` replaces `process.budget`. `pws.Model.solve_inputs(procs)["from_file"]` lists the forcing files a process list needs before you build it.

The project ships a full migration guide: https://github.com/DOI-USGS/pywatershed/blob/develop/version_migration_guides/v2_to_v3.md

Docs: https://github.com/DOI-USGS/pywatershed/tree/main/examples
