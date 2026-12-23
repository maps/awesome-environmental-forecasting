---
name: marine-extremes
description: marine-extremes, fast marine heatwave and cold-spell detection on gridded sea temperature, with a Rust core. Use when finding events over large grids and their dates, duration and intensity.
metadata:
  package: pypi:marine-extremes
  version: "0.2.4"
  checked: "2026-12-23"
  example: read
---

Check the licence first. Version 0.2.4 is under MITNC-1.0, which adds a clause excluding Anthropic and its services to the MIT terms, so it falls outside the usual open source licences. Version 0.2.3 is plain MIT, and the changelog says the algorithms are the same. The example ran on 0.2.3.

```python
import marine_extremes as mx     # pip install "marine-extremes[io]==0.2.3"

# sst: xarray.DataArray of daily temperature with a time dimension
with mx.detect(sst, event="high",
               baseline=mx.FixedBaseline("1991-01-01", "2020-12-31")) as res:
    events = res.events.to_pandas()
print(events[["date_start", "date_end", "duration", "int_max"]])
```

Name `event` every time, `"high"` for heatwaves. Copy the table out inside the `with` block. Events are found per grid cell, so one regional heatwave gives many rows. `lower_bound` is in the units of the input, so convert kelvin to Celsius before using -1.8 for freezing seawater.

The project ships a fuller skill: https://github.com/Radianjayjay/marine-extremes/blob/main/skills/marine-extremes/SKILL.md. The `mcp` extra adds a server started with `marine-extremes-mcp`.

Docs: https://github.com/Radianjayjay/marine-extremes/blob/main/docs/reference.md
