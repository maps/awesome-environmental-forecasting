---
name: pangeo-fish
description: pangeo-fish, a Python package that locates fish from archival tags by matching temperature and depth to an ocean model. Use when geolocating a tagged fish, or when results from an earlier release need redoing.
license: CC0-1.0
metadata:
  package: pypi:pangeo-fish
  version: "2026.12.0"
  checked: "2026-12-23"
  example: ran
---

Recompute anything made with 2026.11.2 or earlier: 2026.12.0 fixes a half-day shift of daily means and changes the smoother, distances and time windows. Delete old run folders before continuing them.

```python
# pip install torch --index-url https://download.pytorch.org/whl/cpu   (first, on Linux without a GPU)
# pip install pangeo-fish                                              (Python 3.12 or later)
from pangeo_fish.helpers import load_tag
tag, tag_log, time_slice = load_tag(
    tag_root="https://data-taos.ifremer.fr/demo/tag/tag/", tag_name="A19124")
tag["tagging_events"]   # release and recapture or death
tag_log                 # temperature and pressure while the fish was at large
```

From there the helpers run in order: `load_model()`, `compute_diff()`, `compute_emission_pdf()`, `combine_pdfs()`, `optimize_pdf()`. The base demo notebook shows each with its regridding step. `load_model()` downloads from Copernicus Marine and needs a free account, unless `uri` points to your own copy.

`sigma`, `initial_std` and `recapture_std` are now in kilometres; earlier releases used radians. Time steps without data are neutral by default (`missing="neutral"`), and `compute_diff()` takes the median of a step. The old command line is gone.

Docs: https://pangeo-fish.github.io/pangeo-fish/
