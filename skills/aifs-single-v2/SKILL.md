---
name: aifs-single-v2
description: AIFS Single v2, ECMWF's operational deterministic AI weather model with ocean waves. Use when running one 15-day global forecast from open data, or updating code written for AIFS Single 1.0 or 1.1.
license: CC0-1.0
metadata:
  package: hf:ecmwf/aifs-single-2.0
  version: "2.0"
  checked: "2026-12-23"
  example: read
---

ECMWF has run this checkpoint four times a day since 12 May 2026 and publishes the output as open data, so download that when you only need the forecast. Version 2 adds 11 wave variables, snow cover and a 10 hPa level. Input code for 1.1 therefore lacks fields.

```bash
hf download ecmwf/aifs-single-2.0 --local-dir aifs-single-2.0
cd aifs-single-2.0
uv run --extra inference anemoi-inference run inference.yaml date=2026-12-01T00 lead_time=240h
```

Run from the repository's own `pyproject.toml`. It pins `anemoi-inference` 0.8.3, `anemoi-models` 0.9.3 and torch 2.7, well behind the current releases. You need Linux, Python 3.11 to 3.13 and an Ampere or newer NVIDIA GPU, because the model uses FlashAttention.

`inference.yaml` fetches the initial state from ECMWF open data and writes `output.grib`. If you build the state yourself with `SimpleRunner`, supply mean wave direction as `cos_mwd` and `sin_mwd`, geopotential in m²/s² instead of height, and NaN over sea for `sd`, `swvl1` and `swvl2`; the notebook shows each step. For lower memory set `ANEMOI_INFERENCE_NUM_CHUNKS=16`.

Docs: https://huggingface.co/ecmwf/aifs-single-2.0
