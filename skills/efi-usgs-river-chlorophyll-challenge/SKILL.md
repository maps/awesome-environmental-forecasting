---
name: efi-usgs-river-chlorophyll-challenge
description: EFI-USGS River Chlorophyll Challenge, daily river chlorophyll-a forecasts. Use when getting its targets, or formatting, validating or submitting a 30-day forecast for USGS or Sacramento Delta sites.
license: CC0-1.0
metadata:
  package: github:eco4cast/usgsrc4cast-ci
  version: "none"
  checked: "2026-12-23"
  example: ran
---

The one variable is `chla` (µg/L, daily mean, `P1D`), up to 30 days ahead. Site ids start with `USGS-` or, since August 2026, `DWR-` for the five Delta sites.

Submit with `submit(forecast_file=f, project_id="usgsrc4cast")` from the repository's `python/submit.py` or `R/eco4cast-helpers/submit.R`. The Python helper calls the AWS command line and moves `~/.aws` aside while it runs. If you upload with the AWS CLI yourself, set `AWS_REQUEST_CHECKSUM_CALCULATION=when_required`; without it recent versions store a corrupted file and still report success. A `model_id` containing `example` needs no registration and is left out of analyses.

```python
import pandas as pd, urllib.request as u
u.urlretrieve("https://raw.githubusercontent.com/eco4cast/usgsrc4cast-ci/main/python/forecast_output_validator.py", "forecast_output_validator.py")
from forecast_output_validator import forecast_output_validator
obs = pd.read_csv("https://sdsc.osn.xsede.org/bio230014-bucket01/challenges/targets/project_id=usgsrc4cast/duration=P1D/river-chl-targets.csv.gz")
last = obs[obs.site_id == "DWR-MHO"].dropna().iloc[-1].observation
t0 = pd.Timestamp.today().normalize()
fc = pd.DataFrame([(t0 + pd.Timedelta(days=h), p, v) for h in range(1, 31)
                   for p, v in (("mu", last), ("sigma", 0.3 * h**0.5))], columns=["datetime", "parameter", "prediction"])
fc = fc.assign(project_id="usgsrc4cast", model_id="rw_example", reference_datetime=t0, duration="P1D",
               site_id="DWR-MHO", family="normal", variable="chla")
f = f"usgsrc4cast-{t0:%Y-%m-%d}-rw_example.csv"; fc.to_csv(f, index=False)
print(forecast_output_validator(f))
```

Docs: https://projects.ecoforecast.org/usgsrc4cast-ci/instructions.html
