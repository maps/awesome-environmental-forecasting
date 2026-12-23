---
name: river-route
description: river-route, Muskingum routing of runoff through large river networks in Python. Use when turning catchment or gridded runoff into discharge, or moving a river-route 1.x or 2.x config to 3.0.
license: CC0-1.0
metadata:
  package: pypi:river-route
  version: "3.0.2"
  checked: "2026-12-23"
  example: ran
---

Install with `pip install river-route`. Version 3 needs Python 3.14 on macOS or Linux; an older Python silently gets 2.1.1, whose classes and files differ.

```python
import river_route as rr

conf = rr.Configs(network_file="network.parquet", forcing="catchment",
                  forcing_files=["runoff.nc"], discharge_dir="out")
conf.deep_validate()
rr.Router(conf).route()          # out/discharge_runoff.zarr, variable Q in m3/s
```

`rr.Router` replaces `Muskingum` and `RapidMuskingum`, and takes only a `Configs` object. Unit hydrograph routing (`UnitMuskingum`) is removed. Config files are JSON, read with `rr.Configs.from_json()`. Always set `forcing` (`catchment`, `grid` or `ecmwf_grib`): the default, `channel`, ignores runoff.

The network table needs `riverId`, `nextRiverId` (-1 at outlets), `muskingumK` in seconds, `muskingumX`, `riverIndex` and `upstreamCount`, with rows in depth-first order, headwaters first. Runoff files hold `catchment_runoff(riverId, time)` with a `units` attribute of `m3`, `m` or `mm`, and `catchment_area` in m2, in the same river order. `examples/migrate_v2_to_v3.py` in the repository converts version 2 inputs.

Docs: https://github.com/rileyhales/river-route/tree/main/docs
