---
name: xhydro
description: "xHydro, hydrological analysis on xarray: watersheds, flood frequency, hydrological model runs. Use when fitting return periods to streamflow, or running Hydrotel or Raven from Python."
license: CC0-1.0
metadata:
  package: pypi:xhydro
  version: "0.9.1"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install xhydro "xsdba<0.8"`. Without the pin a fresh pip install of 0.9.1 fails on import with `No module named 'xclim.compute'`, because newer `xsdba` expects a newer `xclim` than it gets.

```python
import xhydro as xh
import xhydro.frequency_analysis as xhfa

# ds: Dataset with daily q(id, time), attrs units="m3 s-1"
peaks = xh.indicators.get_yearly_op(ds, input_var="q", op="max", timeargs={"annual": {}},
                                    missing="pct", missing_options={"tolerance": 0.15})
params = xhfa.local.fit(peaks, distributions=["genextreme", "gumbel_r"], method="ML")
q_t = xhfa.local.parametric_quantiles(params, return_period=[20, 100]).compute()
aic = xhfa.local.criteria(peaks, params).compute()
```

`return_period` is the only accepted name since 0.7.0; `t`, `rp` and `return_periods` are removed. Results are lazy, with one value per `scipy_dist`.

Hydrological model classes return results from `get_outputs()` (`get_streamflow()` before 0.8.0), streamflow is always named `q`, and the spatial dimension is `subbasin_id` or `unit_id`. Raven needs the extra `xhydro[raven]`.

Docs: https://xhydro.readthedocs.io
