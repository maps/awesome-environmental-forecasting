---
name: aifs-ens-v2
description: AIFS ENS v2, ECMWF's operational AI ensemble weather model. Use when running your own 15-day ensemble members, or updating code written for AIFS ENS 1.0.
license: CC0-1.0
metadata:
  package: hf:ecmwf/aifs-ens-2.0
  version: "2.0"
  checked: "2026-12-23"
  example: read
---

ECMWF has run this model with 51 members four times a day since 12 May 2026 and publishes the output as open data; run it yourself when you need other members or start states. Version 2 adds ocean waves, soil moisture, convective precipitation and a 10 hPa level to the inputs or outputs of version 1.

```bash
hf download ecmwf/aifs-ens-2.0 --local-dir aifs-ens-2.0
cd aifs-ens-2.0
uv run --extra inference anemoi-inference run inference.yaml date=2026-12-01T00 lead_time=240h
```

Each run gives one member. The model draws new noise every time, so repeat the command for more members and give each its own output path. ECMWF also perturbs the start: member 0 begins from the control and 1 to 50 from perturbed initial conditions, which the notebook selects with `number`.

Run from the repository's `pyproject.toml`. It pins `anemoi-inference` 0.8.3 and `anemoi-models` 0.11.2, a different `anemoi-models` from AIFS Single v2, so keep the two in separate environments. You need Linux and an Ampere or newer NVIDIA GPU.

Docs: https://huggingface.co/ecmwf/aifs-ens-2.0
