---
name: movement
description: movement, a Python package for animal pose and trajectory data on xarray. Use when loading DeepLabCut, SLEAP or similar tracks, cleaning them, computing speed or path metrics, or updating code written for 0.17 or earlier.
license: CC0-1.0
metadata:
  package: pypi:movement
  version: "0.18.0"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install movement` (Python 3.12 or later).

```python
import numpy as np
from movement.io import load_poses, save_dataset
from movement.filtering import filter_by_confidence
from movement.kinematics import compute_path_length
rng = np.random.default_rng(0)
pos = rng.normal(size=(100, 2, 3, 2)).cumsum(axis=0)  # time, space, keypoint, individual
ds = load_poses.from_numpy(pos, rng.uniform(size=(100, 3, 2)), individual_names=["a", "b"],
                           keypoint_names=["snout", "centre", "tail"], fps=30, source_software="numpy")
ds["position"] = filter_by_confidence(ds.position, ds.confidence, threshold=0.6)
centre = ds.position.sel(keypoint="centre")
length = compute_path_length(centre.sel(time=slice(0, 2)), nan_policy="omit")
save_dataset(ds, "tracks.nc")
```

For tracker output use `load_dataset(path, source_software="DeepLabCut", fps=30)`. Reopen a saved netCDF with `xarray.open_dataset()`. Saving fails if `from_numpy()` was given no `source_software`.

Dimensions are singular since 0.17: `keypoint` and `individual`. `compute_path_length()` has no `start` or `stop`; slice time first. In 0.18 its `nan_policy` is `"interpolate"` or `"omit"`, the software-specific savers take `file=` in place of `file_path=`, and `filter_by_confidence()` keeps points whose confidence is NaN unless you pass `keep_points_with_nan_confidence=False`.

Docs: https://movement.neuroinformatics.dev/
