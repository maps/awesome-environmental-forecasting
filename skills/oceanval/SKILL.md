---
name: oceanval
description: OceanVal, matches ocean model output to observations and writes a validation report. Use when checking NEMO or other NetCDF ocean model runs against gridded or point data.
license: CC0-1.0
metadata:
  package: conda-forge:oceanval
  version: "0.7.3"
  checked: "2026-12-23"
  example: read
---

Install from conda-forge, which also supplies CDO and the GDAL libraries: `conda install -c conda-forge oceanval`. A pip install lacks CDO, and the matchup step calls it on every model file.

```python
import oceanval

oceanval.add_gridded_comparison(name="temperature", source="myobs", model_variable="thetao",
                                obs_path="/data/obs/sst.nc", obs_variable="sst",
                                climatology=False)
oceanval.matchup(sim_dir="/data/run1", start=2010, end=2019, n_dirs_down=2,
                 cores=6, ask=False, out_dir="/data/val")
oceanval.validate(data_dir="/data/val", out_dir="/data/val")
```

For your own gridded data `climatology` is required, and leaving it out raises an error: use `True` when the file holds a multi-year average, `False` when its years are real. Give `validate` the matchup folder as `data_dir`, because it looks in the current folder by default. Set `ask=False` for unattended runs, since `matchup` otherwise waits for you to confirm the file mapping. `n_dirs_down` is how many folder levels sit between `sim_dir` and the files. Use `obs_multiplier` and `obs_adder` to bring units into line with the model, and `add_point_comparison` for stations and casts.

Running `oceanval` in a shell opens the browser app added in 0.6.0. It replaces `create_recipes()`, which now warns that it is deprecated. In 0.7.3 vertical calculations need `thickness`, either `"z_level"` or the cell thickness.

Docs: https://plymouthmarinelaboratory.github.io/OceanVal/
