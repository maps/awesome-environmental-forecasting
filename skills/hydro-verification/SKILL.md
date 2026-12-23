---
name: hydro-verification
description: hydro-verification (hyve), ECMWF command-line tools to verify river discharge forecasts. Use when computing CRPS and skill of reforecasts or medium-range ensembles, or extracting station series from grids.
license: CC0-1.0
metadata:
  package: pypi:hydro-verification
  version: "0.1.0"
  checked: "2026-12-23"
  example: ran
---

The PyPI name is hydro-verification, the import name is `hyve`, and the tools are commands: `hyve-extract-timeseries`, `hyve-forecast-crps`, `hyve-clim-benchmark` and `hyve-hydrostats`. It needs Python 3.11, earthkit-data 1.3 and earthkit-meteo 1 or newer, so keep it apart from packages that pin earthkit 0.x.

0.1.0 replaces `hyve-crps-stations` with `hyve-forecast-crps`. In extraction configs `grid.source` is now `{name: mars, options: {...}}`, and station indices refer to the grid order as stored.

```bash
pip install hydro-verification
# reforecasts: one file per date, dims ensemble,time,station; reanalysis: time,station
hyve-forecast-crps --reanalysis reanalysis.nc --reforecast fc/ --output out/
# medium range: each file has a scalar coordinate forecast_reference_time
hyve-forecast-crps score --forecast mr/ --reanalysis reanalysis.nc --output sc/
hyve-forecast-crps aggregate --scores sc/ --start 2026-01-16 --end 2026-01-20 --output crps.nc
```

The variable defaults to `dis` (`--variable` changes it); for grids pass `--spatial_dims lat lon`. `aggregate` selects by valid time (`--by start_time` changes it), so it also needs the scores of forecasts started before `--start` whose lead times reach into the window. It stops if one is missing, unless you add `--allow_missing`.

Docs: https://github.com/ecmwf/hyve
