---
name: wavespectra
description: wavespectra, ocean wave spectra in xarray. Use when computing wave height, period or direction from spectra, splitting wind sea from swell, or tracking swell systems through time.
license: CC0-1.0
metadata:
  package: pypi:wavespectra
  version: "4.10.1"
  checked: "2026-12-23"
  example: ran
---

Here `dset` is a wavespectra dataset with `efth` over time, frequency and direction, plus wind speed, wind direction and depth as `wspd`, `wdir` and `dpt`. The readers, such as `wavespectra.read_ww3`, produce that layout.

```python
import wavespectra

hs = dset.spec.hs()
bulk = dset.spec.stats(["hs", "tm02", "dpm"])
parts = dset.efth.spec.partition.ptm1(dset.wspd, dset.wdir, dset.dpt, swells=2)
sea, swell1 = parts.isel(part=0), parts.isel(part=1)
tracked = dset.efth.spec.partition.track(dset.wspd, dset.wdir, dset.dpt,
                                         method="ptm1", swells=2)
```

Part 0 is wind sea and the rest are swells. `track()` replaced `ptm1_track()` in 4.6.0, and its outputs are now `track_id` and `ntracks`. Partition from `dset.efth`, because the Dataset accessor warns ahead of version 5; `wavespectra.set_options(dataset_transforms=True)` opts in to the new behaviour.

Recompute any stored `gamma()` values, since 4.10.0 raised the defaults. Use 4.10.1 with WAVEWATCH III output, because it fixes `smooth()` for unsorted directions.

Docs: https://wavespectra.readthedocs.io/en/latest/
