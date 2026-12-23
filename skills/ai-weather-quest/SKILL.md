---
name: ai-weather-quest
description: AI Weather Quest, ECMWF competition for sub-seasonal AI forecasts. Use when preparing, submitting or scoring forecasts for days 19 to 32, MJO phases or tropical storm days with AI-WQ-package.
license: CC0-1.0
metadata:
  package: pypi:AI-WQ-package
  version: "3.37"
  checked: "2026-12-23"
  example: read
---

Forecasts start on a Thursday, and submission closes at 23:59 UTC on the Sunday after. Period `'1'` covers days 19 to 25 and `'2'` days 26 to 32. Take the template array from the package and fill `.values`, so that the coordinates pass its checks. Making the template already signs in to ECBox, so it needs your password too:

`tas`, `mslp`, `pr`: quintile probabilities shaped (5, 121, 240) on a 1.5° grid. `TS`, tropical storm days: terciles by basin, (3, 4), scored only in each basin's storm season. `MJO`: phases 0 to 8 on days 8, 15, 22 and 29, (9, 4), of which only the last two days are scored. Probabilities sum to 1 along the first axis.

Install `sites-toolkit` from ECMWF's own index as well; without it the import fails with `No module named 'sites'`. The password is the one sent for ECBox in August 2026 or in your registration email.

```python
# pip install AI-WQ-package
# pip install "sites-toolkit>=20261005.1" -i https://get.ecmwf.int/repository/pypi-all/simple
from AI_WQ_package import forecast_submission as fs

args = ("tas", "20261224", "1", "MyTeam", "MyModel", password)
fc = fs.AI_WQ_create_empty_dataarray(*args)
fc.values = probabilities            # (5, 121, 240)
fs.AI_WQ_forecast_submission(fc, *args)
fs.AI_WQ_check_submission(*args)
```

Docs: https://ecmwf-ai-weather-quest.readthedocs.io/en/latest/
