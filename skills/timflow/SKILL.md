---
name: timflow
description: timflow, analytic element groundwater models, steady and transient, for layered aquifers. Use when modelling wells, rivers or pumping tests without a grid, or porting TimML or TTim code.
license: CC0-1.0
metadata:
  package: pypi:timflow
  version: "0.5.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install timflow`. It joins TimML and TTim in one package: `timflow.steady` replaces `timml` and `timflow.transient` replaces `ttim`.

```python
import timflow.steady as tfs
import timflow.transient as tft

ml = tfs.ModelMaq(kaq=[10, 20], z=[0, -10, -12, -30], c=500)
tfs.Constant(ml, xr=1000, yr=0, hr=5)
w = tfs.Well(ml, xw=0, yw=0, Qw=800, rw=0.2, layers=1)
ml.solve()
h = ml.head(50, 0)                       # one head per aquifer

mt = tft.ModelMaq(kaq=[10, 20], z=[0, -10, -12, -30], c=[500], Saq=[1e-4, 1e-4], tmin=0.01, tmax=100)
tft.DischargeWell(mt, xw=0, yw=0, rw=0.2, tsandQ=[(0, 800), (30, 0)], layers=1)
mt.solve()
dh = mt.head(50, 0, t=[1, 10, 50])       # aquifer by time
```

Elements attach to the model passed first. Layers count from 0, and a positive discharge takes water out. Transient heads are changes from the start, valid between `tmin` and `tmax`.

0.4.0 swapped the order of `c` and `z` in the general `Model` class, so use keywords. `head_array()` takes scattered points, and `headgrid(parallel=True)` runs in parallel. `timflow.Calibrate` fits steady and transient models together.

Docs: https://timflow.readthedocs.io/en/latest/
