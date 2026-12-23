---
name: flux-data-qaqc
description: flux-data-qaqc, Python quality control and energy-balance closure for eddy covariance towers. Use when correcting latent heat or ET, or partitioning carbon flux, from AmeriFlux or FLUXNET files.
license: CC0-1.0
metadata:
  package: pypi:fluxdataqaqc
  version: "0.7.0"
  checked: "2026-12-23"
  example: ran
---

The PyPI and import name is `fluxdataqaqc`. An INI config file maps your columns and units. `correct_data()` fills ET gaps by default from gridMET, which covers the contiguous United States and needs a download; pass `et_gap_fill=False` elsewhere or offline.

Since 0.5, `Data.partition_nee()` splits carbon flux into GPP and respiration (`gpp_nt`, `reco_nt`) and `Data.calc_pes()` computes energy stored by photosynthesis. Call them on `Data` before building `QaQc`. In 0.7 the closure argument is `storage`, with "ebes" recommended; the older `pes="net"` form is gone. Since 0.4.1, `ebr_corr` is the closure after correction and `ebr_est` is the smoothed ratio that corrected it. By default a day counts only when all its sub-daily values exist after short-gap filling (`daily_frac=1.0`).

```python
# pip install fluxdataqaqc
# US-Tw3_config.ini and its CSV: https://github.com/Open-ET/flux-data-qaqc/tree/master/examples/Basic_usage
from fluxdataqaqc import Data, QaQc
d = Data("US-Tw3_config.ini")
q = QaQc(d)
q.correct_data(meth="ebr", et_gap_fill=False)
df = q.df.rename(columns=q.inv_map)   # q.df keeps your input names, such as LE_PI_F
print(df[["LE", "LE_corr", "ET", "ET_corr", "ebr_corr"]].describe())
monthly = q.monthly_df
```

Docs: https://flux-data-qaqc.readthedocs.io/en/latest/
