---
name: neonutilities-python
description: neonutilities, the Python package for National Ecological Observatory Network (NEON) data. Use when downloading NEON field, sensor, eddy covariance or airborne data in Python.
license: CC0-1.0
metadata:
  package: pypi:neonutilities
  version: "2.0.2"
  checked: "2026-12-23"
  example: read
---

Since June 2026 NEON refuses downloads without an API token. Version 2.0.0 added the new sign-in, and 2.0.1 fixed it for airborne data. Create a free token in your neonscience.org account and pass it as `token=`. The docstring still says a public rate limit applies without one, but the call raises `ConnectionError`.

`load_by_product()` returns a dict of pandas tables, including the variables file. In a script set `check_size=False`, or it waits for you to approve the size. Dates are whole months, `"YYYY-MM"`. Add `include_provisional=True` for recent months that are not in a release yet.

Argument names differ from the R package: `dpid`, `check_size`, `cloud_mode`. Use `by_tile_aop()` for airborne tiles by easting and northing, and `stack_eddy()` for flux files (`DP4.00200.001`).

```python
# pip install neonutilities
import os
import neonutilities as nu
birds = nu.load_by_product(dpid="DP1.10003.001", site="ABBY",
                           startdate="2021-05", enddate="2021-06",
                           check_size=False, token=os.environ["NEON_TOKEN"])
print(list(birds))
```

Docs: https://neon-utilities-python.readthedocs.io/en/latest/
