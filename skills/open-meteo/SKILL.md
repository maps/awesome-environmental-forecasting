---
name: open-meteo
description: Open-Meteo, a keyless weather API with ensemble, seasonal, marine and flood forecasts. Use when you need forecast drivers for a point, ensemble members or spread, or an archive of past ensemble means.
license: CC0-1.0
metadata:
  package: pypi:openmeteo-requests
  version: "1.7.6"
  checked: "2026-12-23"
  example: ran
---

Individual ensemble members are kept for about three days; older dates return empty values with no error. For verification, request an ensemble mean model. The docs say most means are stored from March 2026, but the free address refused dates more than about three months old here, so save what you need. Names end in `_ensemble_mean`, and each variable gains a `_spread` twin. They use the same `/v1/ensemble` address as the members.

ICON ensembles moved to native grids on 6 October 2026 under the same model names, so the returned grid point can differ from older pulls. NOAA's AI ensembles are `ncep_aigefs025` and `ncep_hgefs025_ensemble_mean`. The seasonal API (`https://seasonal-api.open-meteo.com/v1/seasonal`) returns 51 members, from EC46 for 46 days and SEAS5 after that. Its values are not bias-corrected. The flood API still serves GloFAS v4.

The free service is for non-commercial use, under 10,000 calls a day, and the data are CC BY 4.0. Variables come back in the order you asked for them.

```python
# pip install openmeteo-requests numpy
import openmeteo_requests

r = openmeteo_requests.Client().weather_api("https://ensemble-api.open-meteo.com/v1/ensemble", params={
    "latitude": 51.1, "longitude": -4.2, "models": "ecmwf_ifs025_ensemble_mean",
    "hourly": ["temperature_2m", "temperature_2m_spread"],
    "start_date": "2026-12-01", "end_date": "2026-12-03"})[0]
mean, spread = (r.Hourly().Variables(i).ValuesAsNumpy() for i in range(2))
```

Docs: https://open-meteo.com/en/docs/ensemble-mean-api
