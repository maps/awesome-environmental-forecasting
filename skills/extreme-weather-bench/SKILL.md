---
name: extreme-weather-bench
description: Extreme Weather Bench (extremeweatherbench), which scores weather forecasts on 329 heat waves, freezes, cyclones, atmospheric rivers and storms. Use when testing a weather model on high-impact events.
license: CC0-1.0
metadata:
  package: pypi:extremeweatherbench
  version: "1.1.1"
  checked: "2026-12-23"
  example: ran
---

Needs Python 3.12 to 3.14. Data streams from cloud storage without a login, so begin with one case. The run below took about five minutes. `ewb --default` runs every case and takes far longer.

Scores from 1.1 do not match 1.0. Version 1.1.0 changed the peak-error metrics and CAPE, and 1.1.1 screens GHCN station readings before scoring. State the version with your results, and clear any `cache_dir` left from an older one.

Forecast and target classes live in `ewb.inputs` (`ewb.inputs.ZarrForecast`, `ewb.inputs.ERA5`); the old `ewb.forecasts` and `ewb.targets` names are gone. `lead_time` integers are read as hours. Put the run under `if __name__ == "__main__":`, because parallel jobs start new processes.

```python
# pip install extremeweatherbench
import extremeweatherbench as ewb
cases = [c for c in ewb.cases.load_cases() if c.event_type == "heat_wave"][:1]
ev = ewb.inputs.EvaluationObject(
    event_type="heat_wave",
    metric_list=[ewb.metrics.MaximumMeanAbsoluteError(), ewb.metrics.RootMeanSquaredError()],
    target=ewb.defaults.era5_heatwave_target,
    forecast=ewb.defaults.cira_fcnv2_heatwave_forecast)
bench = ewb.evaluate.ExtremeWeatherBench(case_metadata=cases, evaluation_objects=[ev])
df = bench.run_evaluation(parallel_config={"n_jobs": 1})   # pandas DataFrame
```

Docs: https://extremeweatherbench.readthedocs.io/en/latest/
