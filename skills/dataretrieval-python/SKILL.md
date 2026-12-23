---
name: dataretrieval-python
description: dataretrieval for Python, which downloads USGS streamflow, groundwater and water-quality data. Use when fetching gauge records in Python or replacing nwis.get_dv, get_iv and other nwis calls.
license: CC0-1.0
metadata:
  package: pypi:dataretrieval
  version: "1.5.0"
  checked: "2026-12-23"
  example: ran
---

The `nwis` module was removed in 1.5.0, because USGS is retiring the services behind it, and importing it raises an error. Use `waterdata`: `get_daily()` for daily values, `get_continuous()` for 15-minute values, `get_monitoring_locations()` for sites and `get_time_series_metadata()` for what exists. Water Quality Portal calls stay in `wqp`, and modelled water use is in `nwdc.get_wateruse()`.

Site numbers carry an agency prefix, "USGS-05427718", and a time range is one string split by a slash. Each call returns a table and a metadata object. The table is long: one row per value with `time`, `value`, `unit_of_measure` and `approval_status` as columns, in no guaranteed order, so sort by `time`. Installing `geopandas` turns it into a GeoDataFrame. No login is needed; a free key in `API_USGS_PAT` raises the rate limit.

```python
# pip install dataretrieval
from dataretrieval import waterdata
df, meta = waterdata.get_daily(
    monitoring_location_id="USGS-05427718",
    parameter_code="00060",      # discharge, ft^3/s
    statistic_id="00003",        # daily mean
    time="2024-10-01/2024-10-10",
)
flow = df.sort_values("time").set_index("time")["value"]
```

Docs: https://doi-usgs.github.io/dataretrieval-python/
