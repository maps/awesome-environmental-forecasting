---
name: rslearn
description: rslearn, Ai2's tool for building remote-sensing training sets and fine-tuning models on them. Use when labels need matching imagery from several sources, or when fine-tuning OlmoEarth.
license: CC0-1.0
metadata:
  package: pypi:rslearn
  version: "0.1.20"
  checked: "2026-12-23"
  example: ran
---

rslearn cuts imagery to windows, boxes in space and time that act as training examples. A `config.json` in the dataset folder names each layer, its bands and its source. The quickstart in the docs has one for Sentinel-2 from Planetary Computer, which needs no login.

```bash
pip install "rslearn[extra]"
rslearn dataset add_windows --root ds --group default --name devon \
    --utm --resolution 10 --src_crs EPSG:4326 --box=-4.13,51.07,-4.11,51.08 \
    --start 2025-06-01T00:00:00+00:00 --end 2025-08-01T00:00:00+00:00
rslearn dataset prepare --root ds        # match scenes to windows
rslearn dataset materialize --root ds    # write GeoTIFFs under ds/windows/
rslearn model fit --config model.yaml
```

Install the `extra` group; plain `pip install rslearn` stops at import because `einops` is missing. Sources that are not cloud-optimised need `rslearn dataset ingest` between prepare and materialize. Give train and validation windows different groups or tags, since the quickstart begins with both on the same data.

Release 0.1.20 applies the `filters` set on classification, detection and regression tasks, which earlier versions ignored, so results from such configs will change.

Docs: https://allenai.github.io/rslearn/
