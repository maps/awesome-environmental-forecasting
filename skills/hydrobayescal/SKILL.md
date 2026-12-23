---
name: hydrobayescal
description: HydroBayesCal, Bayesian calibration of TELEMAC, OpenFOAM and Delft3D models with a Gaussian process surrogate. Use when calibrating roughness or sediment parameters of a slow hydrodynamic model.
license: CC0-1.0
metadata:
  package: pypi:hydrobayescal
  version: "1.16.0"
  checked: "2026-12-23"
  example: read
---

Install with `pip install hydrobayescal`; the import name is `hydroBayesCal`. The solver itself must already run on the machine. Development and testing are on Linux.

```python
import hydroBayesCal as hbc

print(hbc.available_drivers())
hbc.copy_driver("bal_telemac.py", "my_case")
hbc.copy_driver("config_Telemac.py", "my_case")
# edit my_case/config_Telemac.py, then in a TELEMAC shell:
#   python bal_telemac.py --config config_Telemac.py
df = hbc.extract_results("r2d.slf", variable="WATER DEPTH", x=[371522.5], y=[5345152.0])
```

The config file holds the paths, solver settings, parameter ranges, measurement file and sampling sizes. `max_runs` is the total number of solver runs. `init_runs` is the most the first design may use: with the shipped `adaptive_init_runs = True` it stops earlier once the design is good enough, and the runs saved go to the later search.

Several releases change results, so pin the version for a study. Since 1.16.0 one relative `measurement_error` is no longer applied to targets measured from a datum, such as `WATER LEVEL` or `BED ELEVATION`: fill their `<target>_ERROR` column. Each run logs its random seed; set `sampling["random_seed"]` to that number to repeat it. Since 1.14 emulator inputs are scaled by default.

Docs: https://hydrobayescal.readthedocs.io
