---
name: aifs-subs-v0-1
description: AIFS-SUBS v0.1, ECMWF's open beta AI ensemble for sub-seasonal forecasts. Use when making global daily forecasts for weeks 2 to 6, or anomalies against the model's own hindcasts.
license: CC0-1.0
metadata:
  package: hf:ecmwf/aifs-subs-0.1
  version: "0.1"
  checked: "2026-12-23"
  example: read
---

The model steps 24 hours at a time out to 46 days on the O96 grid, about 100 km. It needs two states 24 hours apart, and pressure levels up to 2 hPa. The project's notebook takes them from ERA5, which needs a free Climate Data Store key and trails real time by five days.

```python
# pip install "anemoi-inference[huggingface]==0.11.0" anemoi-models==0.9.6 anemoi-transform==0.4.1
from anemoi.inference.runners.simple import SimpleRunner

runner = SimpleRunner({"huggingface": "ecmwf/aifs-subs-0.1"})
state = {"date": date, "fields": fields}      # each field: (2, points), t-24h then t
for out in runner.run(input_states=state, lead_time=1104):   # hours; 46 days
    save(out["date"], out["fields"]["2t"])
```

Each run is one member with fresh noise; ECMWF typically uses 100. Read the result as an anomaly: at weeks 3 to 6 the model's drift is larger than the signal, so rerun the same calendar dates over past years (ECMWF uses 20 years, five start dates, ten members) and subtract that mean at the same lead time.

The shipped `inference.yaml` names no input source, so the command line needs one added. You need an Ampere or newer NVIDIA GPU and FlashAttention, which the pip line above does not install: add a `flash-attn` build that matches your PyTorch and CUDA, or copy the versions pinned in the repository's `pyproject.toml`. The years 2007 to 2011 were held out of training, so test there.

Docs: https://huggingface.co/ecmwf/aifs-subs-0.1
