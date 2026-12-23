---
name: pysteps
description: pysteps, ensemble rainfall nowcasting from radar. Use when extrapolating radar rain for the next few hours, blending it with a weather model, or moving version 1 code to version 2.
license: CC0-1.0
metadata:
  package: pypi:pysteps
  version: "2.1.0"
  checked: "2026-12-23"
  example: ran
---

Version 2 (December 2026) passes one `xarray.Dataset` through every step. Importers, `to_rainrate`, `dB_transform` and motion methods each take a dataset and return one; the older tuples of array, quality and metadata are gone.

```python
from datetime import datetime
from pysteps import motion, nowcasts
from pysteps.utils import conversion, transformation
from pysteps.xarray_helpers import convert_input_to_xarray_dataset

ds = convert_input_to_xarray_dataset(rain, None, metadata, startdate=datetime(2026, 12, 1), timestep=300)
db = transformation.dB_transform(conversion.to_rainrate(ds), threshold=0.1, zerovalue=-15.0).fillna(-15.0)
db = motion.get_method("LK")(db)                 # adds velocity_x, velocity_y
fc = nowcasts.get_method("steps")(db.isel(time=slice(-3, None)), 6, n_ens_members=20,
                                  precip_thr=-10.0, kmperpixel=1.0, timestep=5)
fc = transformation.dB_transform(fc, threshold=-10.0, inverse=True)
members = fc[fc.attrs["precip_var"]]             # (ens_number, time, y, x)
```

With radar files, start from `io.read_timeseries()`, which already returns the dataset. `metadata` is the same dictionary as before; leave `transform` out of it when the data are untransformed, because `None` raises an error in `to_rainrate`. A stereographic `projection` string must include `+x_0` and `+y_0`, or the conversion stops with a `KeyError`. PyPI has wheels for Windows and x86-64 Linux only, so `pip` compiles from source on a Mac.

`rapsd` in 2.1.0 computes the spectrum itself; pass `fft_method=None` if yours is already a power spectrum, or the result is silently wrong. Blending uses `preprocess_nwp_data`, stores skill as JSON and ignores old `.pkl` files. Importer plugins need `pysteps-nwp-importers` 2.0 or later.

Docs: https://pysteps.readthedocs.io/en/stable/
