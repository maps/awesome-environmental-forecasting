---
name: openfloodhub
description: OpenFloodHub, a small neural network per USGS river gauge with a self-hosted 12-hour flood forecast map. Use when setting up local flood forecasts for a few US gauges with a long record.
license: CC0-1.0
metadata:
  package: github:abhiramm7/openfloodhub
  version: "0.2.1"
  checked: "2026-12-23"
  example: read
---

OpenFloodHub is a repository to run and adapt, with no pip package. It trains one model of about 50,000 weights per gauge, so each gauge needs a few years of hourly record. For places without a gauge use a global model such as Google Flood Hub.

```bash
git clone https://github.com/abhiramm7/openfloodhub && cd openfloodhub
uv venv --python 3.12 .venv
uv pip install -r requirements.txt
.venv/bin/python -m flood_warning.predict        # bundled weights, 7 Washington DC gauges
# for your own gauges: add rows to flood_warning/sites.py, then
.venv/bin/python -m flood_warning.fetch
.venv/bin/python -m flood_warning.train 01646500     # one gauge a run: use your gauge's id
.venv/bin/python -m flood_warning.thresholds
```

Use `uv pip`, because the README's `.venv/bin/pip` is missing from a venv made by uv. `predict` can take more than five minutes and writes `outputs/dmv-cnn-12h/preds.json`; copy it to `web/` for the map. Flows are in m3/s.

`USGS_API_KEY` is optional. `GOOGLE_FLOOD_API_KEY` adds Google's forecast for comparison. Skill drops as basins get smaller: 12-hour test NSE is 0.95 on the Potomac and 0.02 on a 3.6 square mile creek. The authors call it a research prototype, so do not use it for warnings.

Docs: https://github.com/abhiramm7/openfloodhub
