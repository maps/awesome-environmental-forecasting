---
name: hydromodpy
description: HydroModPy, catchment-scale shallow groundwater models on MODFLOW from one TOML file. Use when building a catchment water-table model, or moving a HydroModPy 1.x script to 2.
license: CC0-1.0
metadata:
  package: pypi:hydromodpy
  version: "2.0.2"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install "hydromodpy>=2"` on Python 3.11 to 3.13. Version 2 installs only on Linux x86-64 (glibc 2.35 or newer), macOS arm64 and Windows, because it pins `whitebox-workflows`, which has wheels for those alone. On Linux arm64 an unpinned install silently gives 1.0.0, a different interface.

```bash
hmp workspace init .
hmp project new getting_started --workspace .
hmp run projects/getting_started/run_demo.toml
hmp ls
hmp show demo --detail
```

Version 1 was Python scripts around a `Watershed` object. In version 2 every setting is a key in a TOML file, there are no setter calls, and each run is a folder under `runs/` with Zarr, Parquet and JSON files. The first run downloads the MODFLOW programs.

Write units with values, as in `"30 m"`. Version 2 stores SI units, so divide a version 1 conductivity in m/day by 86400 or give its unit. Read results in Python with `hmp.open("projects/getting_started").store.latest().read("head")` after `import hydromodpy as hmp`. `hmp check` tests a file before a run, and `hmp doctor --fix-config` rewrites renamed keys.

Docs: https://docs.hydromodpy.fr/main/
