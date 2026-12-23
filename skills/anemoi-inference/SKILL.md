---
name: anemoi-inference
description: anemoi-inference, ECMWF's runner for Anemoi weather checkpoints. Use when running AIFS or your own Anemoi-trained model, or when older inference code breaks on dates, runners or `input_state`.
license: CC0-1.0
metadata:
  package: pypi:anemoi-inference
  version: "0.14.4"
  checked: "2026-12-23"
  example: ran
---

For a published AIFS checkpoint, install the versions its Hugging Face `pyproject.toml` pins (0.8.3 for AIFS v2), because the checkpoint needs matching `anemoi-models` and torch. Use the current release for models you train.

```python
# pip install "anemoi-inference[huggingface]"
import datetime
from anemoi.inference.runners.simple import SimpleRunner

runner = SimpleRunner("model.ckpt", device="cuda", seed=42)   # or {"huggingface": "org/name"}
state = {"date": datetime.datetime(2026, 12, 1), "fields": fields,   # name -> (steps, points)
         "latitudes": lats, "longitudes": lons}
for out in runner.run(input_states=state, lead_time=240):     # hours
    print(out["date"], out["fields"]["2t"].shape)
```

The argument is `input_states`; releases before 0.11 called it `input_state`. You supply all prognostic and constant fields, on the model's grid; the runner computes only solar and calendar forcings.

From the command line: `anemoi-inference run config.yaml date=2026-12-01T00 lead_time=240h`. The runner now defaults to `auto`, which reads the task from the checkpoint. `create_input_state()` takes `dates=[t-6h, t]`, the exact input times, in place of one date (0.13). Set `seed:` in the config, since 0.14 ignores `ANEMOI_BASE_SEED`. The `opendata` input comes from `anemoi-plugins-ecmwf-inference[opendata]`.

Docs: https://anemoi.readthedocs.io/projects/inference/en/latest/
